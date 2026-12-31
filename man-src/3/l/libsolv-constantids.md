---

title: "libsolv-constantids(3)"
name: "libsolv-constantids"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsolv-constantids/"
description: "libsolv-constantids – fixed Ids for often used strings"
---

<p>libsolv-constantids – fixed Ids for often used strings</p> <h2>DESCRIPTION</h2>
<p>Constant Ids are Ids of strings that are often needed. They are defined to ease programming and reduce the number of pool_str2id calls. The constant Ids are part of the binary ABI of libsolv, a minor version update will only add new constants and not change existing Ids to maintain compatibility. The on-disk solv format does not use the fixed Ids, but instead references the strings, so solv files can still be read when the ABI is broken.</p> <h2>SPECIAL STRINGS</h2>
<p><b>ID_EMPTY &quot;&quot;</b></p>
<p>The empty string. It will always have Id 1.</p>
<p><b>SYSTEM_SYSTEM &quot;system:system&quot;</b></p>
<p>The name of the always installed &quot;system&quot; solvable.</p> <h2>SOLVABLE ATTRIBUTES</h2>
<p>These are Ids for keynames of attributes. They can be used in the lookup and storage functions to select the correct attribute in the solvable. The descriptions below describe the intended semantics of the values stored in the attribute with the keyname.</p>
<p><b>SOLVABLE_NAME &quot;solvable:name&quot;</b></p>
<p>The name of the package.</p>
<p><b>SOLVABLE_ARCH &quot;solvable:arch&quot;</b></p>
<p>The architecture of the package. See the Solvable Architecture section for predefined architecture Id values.</p>
<p><b>SOLVABLE_EVR &quot;solvable:evr&quot;</b></p>
<p>The version of the package. It usually consists of some combination of the Epoch, the Version, and the Release of the solvable.</p>
<p><b>SOLVABLE_VENDOR &quot;solvable:vendor&quot;</b></p>
<p>A vendor string. Usually the company or group that created the binary package.</p>
<p><b>SOLVABLE_PROVIDES &quot;solvable:provides&quot;</b></p>
<p>Stores an array of dependency Ids that describe the capabilities that the package provides.</p>
<p><b>SOLVABLE_OBSOLETES &quot;solvable:obsoletes&quot;</b></p>
<p>Stores an array of dependency Ids that describe the packages that this package replaces.</p>
<p><b>SOLVABLE_CONFLICTS &quot;solvable:conflicts&quot;</b></p>
<p>Stores an array of dependency Ids that describe the capabilities that this package conflicts with, i.e. that can’t be installed together with this package.</p>
<p><b>SOLVABLE_REQUIRES &quot;solvable:requires&quot;</b></p>
<p>Stores an array of dependency Ids that describe the capabilities that also must be installed when this package is installed.</p>
<p><b>SOLVABLE_RECOMMENDS &quot;solvable:recommends&quot;</b></p>
<p>Stores an array of dependency Ids that describe the capabilities that also should be installed when this package is installed. It’s not an error if not all capabilities can be met.</p>
<p><b>SOLVABLE_SUGGESTS &quot;solvable:suggests&quot;</b></p>
<p>Stores an array of dependency Ids that describe the capabilities that also useful to have installed when this package is installed. This is intended to provide a hint to the user about other packages.</p>
<p><b>SOLVABLE_SUPPLEMENTS &quot;solvable:supplements&quot;</b></p>
<p>Stores an array of dependency Ids that define that this package should be installed if one of the capabilities is met. This is like the recommends attribute, but works in the reverse way.</p>
<p><b>SOLVABLE_ENHANCES &quot;solvable:enhances&quot;</b></p>
<p>Stores an array of dependency Ids that define that this package is useful to have installed if one of the capabilities is met. This is like the suggests attribute, but works in the reverse way.</p>
<p><b>SOLVABLE_SUMMARY &quot;solvable:summary&quot;</b></p>
<p>The summary should be a short string without any newlines that describes what a package does.</p>
<p><b>SOLVABLE_DESCRIPTION &quot;solvable:description&quot;</b></p>
<p>The description should be a more verbose description about what a package does. It may consist of multiple lines.</p>
<p><b>SOLVABLE_DISTRIBUTION &quot;solvable:distribution&quot;</b></p>
<p>The distribution is a short string that describes the OS and OS version this package is built for.</p>
<p><b>SOLVABLE_AUTHORS &quot;solvable:authors&quot;</b></p>
<p>A list of authors of this package. This attribute was used in SUSE packages.</p>
<p><b>SOLVABLE_PACKAGER &quot;solvable:packager&quot;</b></p>
<p>The person who created the binary package, see also the vendor attribute.</p>
<p><b>SOLVABLE_GROUP &quot;solvable:group&quot;</b></p>
<p>The package group that this package belongs to. See also the keywords attribute.</p>
<p><b>SOLVABLE_URL &quot;solvable:url&quot;</b></p>
<p>An URL that points to more information about the package.</p>
<p><b>SOLVABLE_KEYWORDS &quot;solvable:keywords&quot;</b></p>
<p>list of keyword string IDs used for tagging this package.</p>
<p><b>SOLVABLE_LICENSE &quot;solvable:license&quot;</b></p>
<p>The license(s) of this package.</p>
<p><b>SOLVABLE_BUILDTIME &quot;solvable:buildtime&quot;</b></p>
<p>The seconds since the unix epoch when the binary package was created.</p>
<p><b>SOLVABLE_BUILDHOST &quot;solvable:buildhost&quot;</b></p>
<p>The name of the host on which the binary package was created.</p>
<p><b>SOLVABLE_EULA &quot;solvable:eula&quot;</b></p>
<p>If this attribute is present the user should be asked to accept the end user license agreement before the package gets installed.</p>
<p><b>SOLVABLE_CPEID &quot;solvable:cpeid&quot;</b></p>
<p>A Common Platform Enumeration string describes the platform this package is intended for. See also the distribution attribute.</p>
<p><b>SOLVABLE_MESSAGEINS &quot;solvable:messageins&quot;</b></p>
<p>A message that should be displayed to the user when the package gets installed.</p>
<p><b>SOLVABLE_MESSAGEDEL &quot;solvable:messagedel&quot;</b></p>
<p>A message that should be displayed to the user when the package gets erased.</p>
<p><b>SOLVABLE_INSTALLSIZE &quot;solvable:installsize&quot;</b></p>
<p>The disk space in bytes needed when installing the package.</p>
<p><b>SOLVABLE_DISKUSAGE &quot;solvable:diskusage&quot;</b></p>
<p>A SUSE extension that stores for each directory the needed amount of disk space in kilobytes and inodes.</p>
<p><b>SOLVABLE_FILELIST &quot;solvable:filelist&quot;</b></p>
<p>A list of files that the package contains.</p>
<p><b>SOLVABLE_INSTALLTIME &quot;solvable:installtime&quot;</b></p>
<p>The seconds since the unix epoch when the binary package was installed on the system.</p>
<p><b>SOLVABLE_MEDIADIR &quot;solvable:mediadir&quot;</b></p>
<p>The directory on the repository that contains the package. If this attribute is set to void, the package architecture is used as directory.</p>
<p><b>SOLVABLE_MEDIAFILE &quot;solvable:mediafile&quot;</b></p>
<p>The filename on the repository that contains the package. If this attribute is set to void, the canonical file name of the package is used (i.e. a combination of the name, version, architecture).</p>
<p><b>SOLVABLE_MEDIANR &quot;solvable:medianr&quot;</b></p>
<p>The media number. This is an integer describing on which of a multi-part media set this package is on.</p>
<p><b>SOLVABLE_MEDIABASE &quot;solvable:mediabase&quot;</b></p>
<p>This attribute can be used to overwrite the repositories base url.</p>
<p><b>SOLVABLE_DOWNLOADSIZE &quot;solvable:downloadsize&quot;</b></p>
<p>The size of the binary package in bytes.</p>
<p><b>SOLVABLE_SOURCEARCH &quot;solvable:sourcearch&quot;</b></p>
<p>The architecture of the source package that this package belongs to.</p>
<p><b>SOLVABLE_SOURCENAME &quot;solvable:sourcename&quot;</b></p>
<p>The name of the source package that this package belongs to. If set to void, the package name attribute is used instead.</p>
<p><b>SOLVABLE_SOURCEEVR &quot;solvable:sourceevr&quot;</b></p>
<p>The version of the source package that this package belongs to. If set to void, the package version attribute is used instead.</p>
<p><b>SOLVABLE_TRIGGERS &quot;solvable:triggers&quot;</b></p>
<p>A list of package triggers for this package. Used in the transaction ordering code.</p>
<p><b>SOLVABLE_CHECKSUM &quot;solvable:checksum&quot;</b></p>
<p>The checksum of the binary package. See the Data Types section for a list of supported algorithms.</p>
<p><b>SOLVABLE_PKGID &quot;solvable:pkgid&quot;</b></p>
<p>A string identifying a package. For rpm packages, this is the md5sum over the package header and the payload.</p>
<p><b>SOLVABLE_HDRID &quot;solvable:hdrid&quot;</b></p>
<p>A string identifying a package. For rpm packages, this is the sha1sum over just the package header.</p>
<p><b>SOLVABLE_LEADSIGID &quot;solvable:leadsigid&quot;</b></p>
<p>A string identifying the signature part of a package. For rpm packages, this is the md5sum from the start of the file up to the package header (i.e. it includes the lead, the signature header, and the padding).</p>
<p><b>SOLVABLE_HEADEREND &quot;solvable:headerend&quot;</b></p>
<p>The offset of the payload in rpm binary packages. You can use this information to download just the header if you want to display information not included in the repository metadata.</p>
<p><b>SOLVABLE_CHANGELOG &quot;solvable:changelog&quot;</b></p>
<p>The array containing all the changelog structures.</p>
<p><b>SOLVABLE_CHANGELOG_AUTHOR &quot;solvable:changelog:author&quot;</b></p>
<p>The author of a changelog entry.</p>
<p><b>SOLVABLE_CHANGELOG_TIME &quot;solvable:changelog:time&quot;</b></p>
<p>The seconds since the unix epoch when the changelog entry was written.</p>
<p><b>SOLVABLE_CHANGELOG_TEXT &quot;solvable:changelog:text&quot;</b></p>
<p>The text of a changelog entry.</p> <h2>SPECIAL SOLVABLE ATTRIBUTES</h2>
<p><b>RPM_RPMDBID &quot;rpm:dbid&quot;</b></p>
<p>The rpm database id of this (installed) package. Usually a small integer number.</p>
<p><b>SOLVABLE_PATCHCATEGORY &quot;solvable:patchcategory&quot;</b></p>
<p>The category field for patch solvables. Should be named “update:category” instead.</p>
<p><b>UPDATE_REBOOT &quot;update:reboot&quot;</b></p>
<p>If this attribute is present the system should be rebooted after the update is installed.</p>
<p><b>UPDATE_RESTART &quot;update:restart&quot;</b></p>
<p>If this attribute is present the software manager should be run again after the update is installed.</p>
<p><b>UPDATE_RELOGIN &quot;update:relogin&quot;</b></p>
<p>If this attribute is present the user should log off and on again after the update is installed.</p>
<p><b>UPDATE_MESSAGE &quot;update:message&quot;</b></p>
<p>A message that should be shown to the user to warn him about anything non-standard.</p>
<p><b>UPDATE_SEVERITY &quot;update:severity&quot;</b></p>
<p>The severity of the update.</p>
<p><b>UPDATE_RIGHTS &quot;update:rights&quot;</b></p>
<p>Any legal or other rights of the update.</p>
<p><b>UPDATE_COLLECTION &quot;update:collection&quot;</b></p>
<p>The array containing the package list of the update.</p>
<p><b>UPDATE_COLLECTION_NAME &quot;update:collection:name&quot;</b></p>
<p>The name of the updated package.</p>
<p><b>UPDATE_COLLECTION_EVR &quot;update:collection:evr&quot;</b></p>
<p>The version of the updated package.</p>
<p><b>UPDATE_COLLECTION_ARCH &quot;update:collection:arch&quot;</b></p>
<p>The architecture of the updated package.</p>
<p><b>UPDATE_COLLECTION_FILENAME &quot;update:collection:filename&quot;</b></p>
<p>The file name of the updated package.</p>
<p><b>UPDATE_REFERENCE &quot;update:reference&quot;</b></p>
<p>The array containing the reference list of the update.</p>
<p><b>UPDATE_REFERENCE_TYPE &quot;update:reference:type&quot;</b></p>
<p>The type of the reference, e.g. bugzilla.</p>
<p><b>UPDATE_REFERENCE_HREF &quot;update:reference:href&quot;</b></p>
<p>The URL of the reference.</p>
<p><b>UPDATE_REFERENCE_ID &quot;update:reference:id&quot;</b></p>
<p>The identification string of the reference, e.g. the bug number.</p>
<p><b>UPDATE_REFERENCE_TITLE &quot;update:reference:title&quot;</b></p>
<p>The title of the reference, e.g. the bug summary.</p>
<p><b>PRODUCT_REFERENCEFILE &quot;product:referencefile&quot;</b></p>
<p>The basename of the product file in the package.</p>
<p><b>PRODUCT_SHORTLABEL &quot;product:shortlabel&quot;</b></p>
<p>An identification string of the product.</p>
<p><b>PRODUCT_DISTPRODUCT &quot;product:distproduct&quot;</b></p>
<p>Obsolete, do not use. Was a SUSE Code-10 product name.</p>
<p><b>PRODUCT_DISTVERSION &quot;product:distversion&quot;</b></p>
<p>Obsolete, do not use. Was a SUSE Code-10 product version.</p>
<p><b>PRODUCT_TYPE &quot;product:type&quot;</b></p>
<p>The type of the product, e.g. “base”.</p>
<p><b>PRODUCT_URL &quot;product:url&quot;</b></p>
<p>An array of product URLs.</p>
<p><b>PRODUCT_URL_TYPE &quot;product:url:type&quot;</b></p>
<p>An array of product URL types.</p>
<p><b>PRODUCT_FLAGS &quot;product:flags&quot;</b></p>
<p>An array of product flags.</p>
<p><b>PRODUCT_PRODUCTLINE &quot;product:productline&quot;</b></p>
<p>A product line string used for product registering.</p>
<p><b>PRODUCT_REGISTER_TARGET &quot;product:regtarget&quot;</b></p>
<p>A target for product registering.</p>
<p><b>PRODUCT_REGISTER_RELEASE &quot;product:regrelease&quot;</b></p>
<p>A release string for product registering.</p>
<p><b>PUBKEY_KEYID &quot;pubkey:keyid&quot;</b></p>
<p>The keyid of a pubkey, consisting of 8 bytes in hex.</p>
<p><b>PUBKEY_FINGERPRINT &quot;pubkey:fingerprint&quot;</b></p>
<p>The fingerprint of a pubkey, usually a sha1sum in hex. Old V3 RSA keys use a md5sum instead.</p>
<p><b>PUBKEY_EXPIRES &quot;pubkey:expires&quot;</b></p>
<p>The seconds since the unix epoch when the pubkey expires.</p>
<p><b>PUBKEY_SUBKEYOF &quot;pubkey:subkeyof&quot;</b></p>
<p>The keyid of the master pubkey for subkeys.</p>
<p><b>PUBKEY_DATA &quot;pubkey:data&quot;</b></p>
<p>The MPI data of the pubkey.</p>
<p><b>SOLVABLE_ISVISIBLE &quot;solvable:isvisible&quot;</b></p>
<p>An attribute describing if the package should be listed to the user or not. Used for SUSE patterns.</p>
<p><b>SOLVABLE_CATEGORY &quot;solvable:category&quot;</b></p>
<p>The category of a pattern.</p>
<p><b>SOLVABLE_INCLUDES &quot;solvable:includes&quot;</b></p>
<p>A list of other patterns that this pattern includes.</p>
<p><b>SOLVABLE_EXTENDS &quot;solvable:extends&quot;</b></p>
<p>A list of other patterns that this pattern extends.</p>
<p><b>SOLVABLE_ICON &quot;solvable:icon&quot;</b></p>
<p>The icon name of a pattern.</p>
<p><b>SOLVABLE_ORDER &quot;solvable:order&quot;</b></p>
<p>An ordering clue of a pattern.</p>
<p><b>SUSETAGS_SHARE_NAME &quot;susetags:share:name&quot;</b></p>
<p>Internal attribute to implement susetags shared records. Holds the name of the solvable used for sharing attributes.</p>
<p><b>SUSETAGS_SHARE_EVR &quot;susetags:share:evr&quot;</b></p>
<p>Internal attribute to implement susetags shared records. Holds the version of the solvable used for sharing attributes.</p>
<p><b>SUSETAGS_SHARE_ARCH &quot;susetags:share:arch&quot;</b></p>
<p>Internal attribute to implement susetags shared records. Holds the architecture of the solvable used for sharing attributes.</p> <h2>SOLVABLE ARCHITECTURES</h2>
<p>Predefined architecture values for commonly used architectures.</p>
<p><b>ARCH_SRC &quot;src&quot;</b></p>
<p>Used for binary packages that contain the package sources.</p>
<p><b>ARCH_NOSRC &quot;nosrc&quot;</b></p>
<p>Used for binary packages that contain some of the package sources, but not all files (because of restrictions).</p>
<p><b>ARCH_NOARCH &quot;noarch&quot;</b></p>
<p>This package can be installed on any architecture. Used for rpm.</p>
<p><b>ARCH_ALL &quot;all&quot;</b></p>
<p>This package can be installed on any architecture. Used for Debian.</p>
<p><b>ARCH_ANY &quot;any&quot;</b></p>
<p>This package can be installed on any architecture. Used for Archlinux and Haiku.</p> <h2>DEPENDENCY IDS</h2>
<p>Namespaces are special modifiers that change the meaning of a dependency. Namespace dependencies are created with the REL_NAMESPACE flag. To make custom namespaces work you have to implement a namespace callback function.</p>
<p>The dependency markers partition the dependency array in two parts with different semantics.</p>
<p><b>NAMESPACE_MODALIAS &quot;namespace:modalias&quot;</b></p>
<p>The dependency is a special modalias dependency that matches installed hardware.</p>
<p><b>NAMESPACE_SPLITPROVIDES &quot;namespace:splitprovides&quot;</b></p>
<p>The dependency is a special splitprovides dependency used to implement updates that include a package split. A splitprovides dependency contains a filename and a package name, it is matched if a package with the provided package name is installed that contains the filename. This namespace is implemented in libsolv, so you do not need a callback.</p>
<p><b>NAMESPACE_LANGUAGE &quot;namespace:language&quot;</b></p>
<p>The dependency describes a language. The callback should return true if the language was selected by the user.</p>
<p><b>NAMESPACE_FILESYSTEM &quot;namespace:filesystem&quot;</b></p>
<p>The dependency describes a filesystem. The callback should return true if the filesystem is needed.</p>
<p><b>NAMESPACE_OTHERPROVIDERS &quot;namespace:otherproviders&quot;</b></p>
<p>This is a hack to allow self-conflicting packages. It is not needed with current rpm version, so do not use this namespace.</p>
<p><b>SOLVABLE_PREREQMARKER &quot;solvable:prereqmarker&quot;</b></p>
<p>This marker partitions the normal require dependencies from the prerequires. It is not needed for dependency solving, but it is used by the transaction ordering algorithm when a dependency cycle needs to be broken (non-prereq deps get broken first).</p>
<p><b>SOLVABLE_FILEMARKER &quot;solvable:filemarker&quot;</b></p>
<p>This marker partitions the package provides dependencies from the synthetic file provides dependencies added by pool_addfileprovides().</p> <h2>DATA TYPES</h2>
<p>Each attribute data is stored with a type, so that the lookup functions know how to interpret the data. The following types are available:</p>
<p><b>REPOKEY_TYPE_VOID &quot;repokey:type:void&quot;</b></p>
<p>No data is stored with this attribute. Thus you can only test if the attribute exists or not. Useful to store boolean values.</p>
<p><b>REPOKEY_TYPE_CONSTANT &quot;repokey:type:constant&quot;</b></p>
<p>The data is a constant 32bit number. The number is stored in the key area, so using it does not cost extra storage space (but you need the extra key space).</p>
<p><b>REPOKEY_TYPE_CONSTANTID &quot;repokey:type:constantid&quot;</b></p>
<p>The data is a constant Id. The Id is stored in the key area, so using it does not cost extra storage space (but you need the extra key space).</p>
<p><b>REPOKEY_TYPE_ID &quot;repokey:type:id&quot;</b></p>
<p>The data is an Id.</p>
<p><b>REPOKEY_TYPE_NUM &quot;repokey:type:num&quot;</b></p>
<p>The data is an unsigned 64bit number.</p>
<p><b>REPOKEY_TYPE_U32 &quot;repokey:type:num32&quot;</b></p>
<p>The data is an unsigned 32bit number. Obsolete, do not use.</p>
<p><b>REPOKEY_TYPE_DIR &quot;repokey:type:dir&quot;</b></p>
<p>The data is an Id of a directory.</p>
<p><b>REPOKEY_TYPE_STR &quot;repokey:type:str&quot;</b></p>
<p>The data is a regular string.</p>
<p><b>REPOKEY_TYPE_BINARY &quot;repokey:type:binary&quot;</b></p>
<p>The data is a binary blob.</p>
<p><b>REPOKEY_TYPE_IDARRAY &quot;repokey:type:idarray&quot;</b></p>
<p>The data is an array of non-zero Ids.</p>
<p><b>REPOKEY_TYPE_REL_IDARRAY &quot;repokey:type:relidarray&quot;</b></p>
<p>The data is an array of non-zero Ids ordered so that it needs less space.</p>
<p><b>REPOKEY_TYPE_DIRSTRARRAY &quot;repokey:type:dirstrarray&quot;</b></p>
<p>The data is a tuple consisting of a directory Id and a basename. Used to store file names.</p>
<p><b>REPOKEY_TYPE_DIRNUMNUMARRAY &quot;repokey:type:dirnumnumarray&quot;</b></p>
<p>The data is a triple consisting of a directory Id and two 32bit unsigned integers. Used to store disk usage information.</p>
<p><b>REPOKEY_TYPE_MD5 &quot;repokey:type:md5&quot;</b></p>
<p>The data is a binary md5sum.</p>
<p><b>REPOKEY_TYPE_SHA1 &quot;repokey:type:sha1&quot;</b></p>
<p>The data is a binary sha1sum.</p>
<p><b>REPOKEY_TYPE_SHA256 &quot;repokey:type:sha256&quot;</b></p>
<p>The data is a binary sha256sum.</p>
<p><b>REPOKEY_TYPE_FIXARRAY &quot;repokey:type:fixarray&quot;</b></p>
<p>The data is an array of structures that have all the same layout (i.e. the same keynames and keytypes in the same order).</p>
<p><b>REPOKEY_TYPE_FLEXARRAY &quot;repokey:type:flexarray&quot;</b></p>
<p>The data is an array of structures that have a different layout.</p>
<p><b>REPOKEY_TYPE_DELETED &quot;repokey:type:deleted&quot;</b></p>
<p>The data does not exist. Used to mark an attribute that was deleted.</p> <h2>REPOSITORY METADATA</h2>
<p>This attributes contain meta information about the repository.</p>
<p><b>REPOSITORY_SOLVABLES &quot;repository:solvables&quot;</b></p>
<p>This attribute holds the array including all of the solvables. It is only used in the on-disk solv files, internally the solvables are stored in the pool’s solvable array for fast access.</p>
<p><b>REPOSITORY_DELTAINFO &quot;repository:deltainfo&quot;</b></p>
<p>This attribute holds the array including all of the delta packages.</p>
<p><b>REPOSITORY_EXTERNAL &quot;repository:external&quot;</b></p>
<p>This attribute holds the array including all of the data to construct stub repodata areas to support on-demand loading of metadata.</p>
<p><b>REPOSITORY_KEYS &quot;repository:keys&quot;</b></p>
<p>This should really be named &quot;repository:external:keys&quot;, it contains an array if Ids that consists of (keyname, keytype) pairs that describe the keys of the stub.</p>
<p><b>REPOSITORY_LOCATION &quot;repository:location&quot;</b></p>
<p>This is used to provide a file name in the stub.</p>
<p><b>REPOSITORY_ADDEDFILEPROVIDES &quot;repository:addedfileprovides&quot;</b></p>
<p>This attribute holds an array of filename Ids, that tell the library, that all of the Ids were already added to the solvable provides.</p>
<p><b>REPOSITORY_RPMDBCOOKIE &quot;repository:rpmdbcookie&quot;</b></p>
<p>An attribute that stores a sha256sum over the file stats of the Packages database. It’s used to detect rebuilds of the database, as in that case the database Ids of every package are newly distributed.</p>
<p><b>REPOSITORY_TIMESTAMP &quot;repository:timestamp&quot;</b></p>
<p>The seconds since the unix epoch when the repository was created.</p>
<p><b>REPOSITORY_EXPIRE &quot;repository:expire&quot;</b></p>
<p>The seconds after the timestamp when the repository will expire.</p>
<p><b>REPOSITORY_UPDATES &quot;repository:updates&quot;</b></p>
<p>An array of structures describing what this repository updates.</p>
<p><b>REPOSITORY_DISTROS &quot;repository:distros&quot;</b></p>
<p>Also an array of structures describing what this repository updates. Seems to be the newer name of REPOSITORY_UPDATES.</p>
<p><b>REPOSITORY_PRODUCT_LABEL &quot;repository:product:label&quot;</b></p>
<p>Should really be called &quot;repository:updates:label&quot;. What distribution is updated with this repository.</p>
<p><b>REPOSITORY_PRODUCT_CPEID &quot;repository:product:cpeid&quot;</b></p>
<p>The cpeid of the platform updated by this repository. Is both used in REPOSITORY_UPDATES and REPOSITORY_DISTROS to maximize confusion.</p>
<p><b>REPOSITORY_REPOID &quot;repository:repoid&quot;</b></p>
<p>An array of Id strings describing keywords/tags about the repository itself.</p>
<p><b>REPOSITORY_KEYWORDS &quot;repository:keywords&quot;</b></p>
<p>An array of Id strings describing keywords/tags about the content of the repository.</p>
<p><b>REPOSITORY_REVISION &quot;repository:revision&quot;</b></p>
<p>An arbitrary string describing the revision of the repository.</p>
<p><b>REPOSITORY_TOOLVERSION &quot;repository:toolversion&quot;</b></p>
<p>Some string describing somewhat the version of libsolv used to create the solv file.</p> <h2>REPOSITORY METADATA FOR SUSETAGS REPOS</h2>
<p>Attributes describing repository files in a susetags repository. <b>SUSETAGS_DATADIR &quot;susetags:datadir&quot;</b>:: The directory that contains the packages.</p>
<p><b>SUSETAGS_DESCRDIR &quot;susetags:descrdir&quot;</b></p>
<p>The directory that contains the repository file resources.</p>
<p><b>SUSETAGS_DEFAULTVENDOR &quot;susetags:defaultvendor&quot;</b></p>
<p>The default vendor used when a package does not specify a vendor.</p>
<p><b>SUSETAGS_FILE &quot;susetags:file&quot;</b></p>
<p>An array of file resources of the repository.</p>
<p><b>SUSETAGS_FILE_NAME &quot;susetags:file:name&quot;</b></p>
<p>The filename of the resource.</p>
<p><b>SUSETAGS_FILE_TYPE &quot;susetags:file:type&quot;</b></p>
<p>The type of the resource, e.g. “META”.</p>
<p><b>SUSETAGS_FILE_CHECKSUM &quot;susetags:file:checksum&quot;</b></p>
<p>The file checksum of the resource.</p> <h2>REPOSITORY METADATA FOR RPMMD REPOS</h2>
<p><b>REPOSITORY_REPOMD &quot;repository:repomd&quot;</b></p>
<p>An array of file resources of the repository.</p>
<p><b>REPOSITORY_REPOMD_TYPE &quot;repository:repomd:type&quot;</b></p>
<p>The type of the resource, e.g. “primary”.</p>
<p><b>REPOSITORY_REPOMD_LOCATION &quot;repository:repomd:location&quot;</b></p>
<p>The location (aka filename) of the resource</p>
<p><b>REPOSITORY_REPOMD_TIMESTAMP &quot;repository:repomd:timestamp&quot;</b></p>
<p>The seconds since the unix epoch when the resource was created.</p>
<p><b>REPOSITORY_REPOMD_CHECKSUM &quot;repository:repomd:checksum&quot;</b></p>
<p>The file checksum of the resource.</p>
<p><b>REPOSITORY_REPOMD_OPENCHECKSUM &quot;repository:repomd:openchecksum&quot;</b></p>
<p>The checksum over the uncompressed contents of the resource.</p>
<p><b>REPOSITORY_REPOMD_SIZE &quot;repository:repomd:size&quot;</b></p>
<p>The size of the resource file.</p> <h2>DELTA PACKAGE ATTRIBUTES</h2>
<p><b>DELTA_PACKAGE_NAME &quot;delta:pkgname&quot;</b></p>
<p>The target package name for the delta package. Applying the delta will recreate the target package.</p>
<p><b>DELTA_PACKAGE_EVR &quot;delta:pkgevr&quot;</b></p>
<p>The version of the target package.</p>
<p><b>DELTA_PACKAGE_ARCH &quot;delta:pkgarch&quot;</b></p>
<p>The architecture of the target package.</p>
<p><b>DELTA_LOCATION_DIR &quot;delta:locdir&quot;</b></p>
<p>The directory in the repository that contains the delta package.</p>
<p><b>DELTA_LOCATION_NAME &quot;delta:locname&quot;</b></p>
<p>The first part of the file name of the delta package.</p>
<p><b>DELTA_LOCATION_EVR &quot;delta:locevr&quot;</b></p>
<p>The version part of the file name of the delta package.</p>
<p><b>DELTA_LOCATION_SUFFIX &quot;delta:locsuffix&quot;</b></p>
<p>The suffix part of the file name of the delta package.</p>
<p><b>DELTA_LOCATION_BASE &quot;delta:locbase&quot;</b></p>
<p>This attribute can be used to overwrite the repositories base url for the delta.</p>
<p><b>DELTA_DOWNLOADSIZE &quot;delta:downloadsize&quot;</b></p>
<p>The size of the delta rpm file.</p>
<p><b>DELTA_CHECKSUM &quot;delta:checksum&quot;</b></p>
<p>The checksum of the delta rpm file.</p>
<p><b>DELTA_BASE_EVR &quot;delta:baseevr&quot;</b></p>
<p>The version of the package the delta was built against.</p>
<p><b>DELTA_SEQ_NAME &quot;delta:seqname&quot;</b></p>
<p>The first part of the delta sequence, the base package name.</p>
<p><b>DELTA_SEQ_EVR &quot;delta:seqevr&quot;</b></p>
<p>The evr part of the delta sequence, the base package evr. Identical to the DELTA_BASE_EVR attribute.</p>
<p><b>DELTA_SEQ_NUM &quot;delta:seqnum&quot;</b></p>
<p>The last part of the delta sequence, the content selection string.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
