# SPDX-License-Identifier: BSD-2-Clause

# Copyright (c) 2026 Phil Thompson <phil@riverbankcomputing.com>


from ..abstract_package import AbstractPackage
from ..qt_metadata import VersionedMetadata


# The Qt meta-data for this package.
_QT_METADATA = {
    'QtNetworkAuth': (
        VersionedMetadata(version=(6, 12, 0), lgpl=False,
            sboms=('qtnetworkauth', ),
        ),
        VersionedMetadata(lgpl=False)
    )
}


class PyQt6_NetworkAuth(AbstractPackage):
    """ The PyQt6-NetworkAuth package. """

    def get_qt_metadata(self):
        """ Return the package-specific meta-data describing the parts of Qt to
        install.
        """

        return _QT_METADATA
