import os
from ScriptCollection.GeneralUtilities import GeneralUtilities
from ScriptCollection.TFCPS.Docker.TFCPS_CodeUnitSpecific_Docker import TFCPS_CodeUnitSpecific_Docker_Functions,TFCPS_CodeUnitSpecific_Docker_CLI


def common_tasks():
    tf:TFCPS_CodeUnitSpecific_Docker_Functions=TFCPS_CodeUnitSpecific_Docker_CLI.parse(__file__)
    tf.do_common_tasks(tf.get_version_of_project())#codeunit-version should always be the same as project-version
    samba_version=tf.tfcps_Tools_General.get_dependency_version_in_resources_folder(os.path.join(tf.get_codeunit_folder(),"Other","Resources"),"Samba")
    # The version is mentioned in the readme of the codeunit and in the readme of the repository.
    for readme_file in [os.path.join(tf.get_codeunit_folder(),"ReadMe.md"),os.path.join(os.path.dirname(tf.get_codeunit_folder()),"ReadMe.md")]:
        GeneralUtilities.replace_regex_each_line_of_file(readme_file,"The currently used Samba\\-version is .*\\.", f"The currently used Samba-version is {samba_version}.")


if __name__ == "__main__":
    common_tasks()
