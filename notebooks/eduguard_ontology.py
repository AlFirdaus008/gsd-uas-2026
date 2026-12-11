"""EduGuard graph names and compatibility for saved experiment artifacts."""

import re

NODE_NAMES = {
    "student": "Student",
    "module": "Module",
    "offering": "ModulePresentation",
    "period": "AcademicPeriod",
    "resource": "LearningResource",
    "assessment": "Assessment",
    "region": "Region",
    "imd_band": "IMDBand",
    "education": "EducationLevel",
    "assessment_type": "AssessmentType",
    "resource_type": "ResourceType",
    "field": "FieldOfStudy"
}
ENTITY_FILE_KEYS = {name: old for old, name in NODE_NAMES.items()}
RELATION_TRIPLETS = {
    "R1": ("Student", "enrolls_in", "ModulePresentation"),
    "R2": ("Module", "offered_as", "ModulePresentation"),
    "R3": ("ModulePresentation", "provides", "LearningResource"),
    "R4": ("ModulePresentation", "has", "Assessment"),
    "R5": ("Student", "accesses", "LearningResource"),
    "R6": ("Student", "submits", "Assessment"),
    "R7": ("ModulePresentation", "held_in", "AcademicPeriod"),
    "R8": ("Student", "lives_in", "Region"),
    "R9": ("Student", "has_deprivation_band", "IMDBand"),
    "R10": ("Student", "has_prior_education", "EducationLevel"),
    "R11": ("Assessment", "is_of_type", "AssessmentType"),
    "R12": ("LearningResource", "is_of_type", "ResourceType"),
    "R13": ("Module", "belongs_to", "FieldOfStudy"),
}
RELATIONS = {name: (source, target) for name, (source, _, target) in RELATION_TRIPLETS.items()}
ENROLLMENT_EDGE = ("Student", "R1", "ModulePresentation")


def canonical_checkpoint(checkpoint):
    """Read checkpoints saved before the node names were aligned with the proposal."""
    node_types, edge_types = checkpoint["metadata"]
    if all(name in ENTITY_FILE_KEYS for name in node_types):
        return checkpoint

    def node_name(name):
        return NODE_NAMES.get(name, name)

    pattern = r"(?<![A-Za-z0-9])(?:" + "|".join(
        sorted(NODE_NAMES, key=len, reverse=True)
    ) + r")(?![A-Za-z0-9])"
    state_dict = {
        re.sub(pattern, lambda match: node_name(match.group()), key): value
        for key, value in checkpoint["state_dict"].items()
    }
    if len(state_dict) != len(checkpoint["state_dict"]):
        raise ValueError("Duplicate state_dict key after node name conversion.")
    return {
        **checkpoint,
        "state_dict": state_dict,
        "in_dim": {node_name(key): value for key, value in checkpoint["in_dim"].items()},
        "vocab": {node_name(key): value for key, value in checkpoint["vocab"].items()},
        "metadata": (
            [node_name(name) for name in node_types],
            [(node_name(source), relation, node_name(target))
             for source, relation, target in edge_types],
        ),
    }
