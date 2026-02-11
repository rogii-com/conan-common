import os
import glob
from conan import ConanFile
from conan.tools.files import copy


class RogiiCommon(ConanFile):
    name = "rogii-common"
    version = "1.0.0"
    package_type = "python-require"


class RogiiBase:
    def package_debug_info(self):
        if self.settings.os == "Windows":
            dst = os.path.join(self.package_folder, "bin")
            for pdb in glob.glob(os.path.join(self.build_folder, "**", "*.pdb"), recursive=True):
                copy(self, os.path.basename(pdb), src=os.path.dirname(pdb), dst=dst)
