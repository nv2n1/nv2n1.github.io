---

title: "libsolv-pool(3)"
name: "libsolv-pool"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsolv-pool/"
description: "libsolv-pool – Libsolv's pool object"
---

<p>libsolv-pool – Libsolv's pool object</p> <h2>PUBLIC ATTRIBUTES</h2>
<p><b>void *appdata</b></p>
<p>A no-purpose pointer free to use for the library user. Freeing the pool simply discards the pointer.</p>
<p><b>Stringpool ss</b></p>
<p>The pool of unified strings.</p>
<p><b>Reldep *rels</b></p>
<p>The pool of unified relation dependencies.</p>
<p><b>int nrels</b></p>
<p>Number of allocated relation dependencies.</p>
<p><b>Repo **repos</b></p>
<p>The array of repository pointers, indexed by repository Id.</p>
<p><b>int nrepos</b></p>
<p>Number of allocated repository array elements, i.e. the size of the repos array.</p>
<p><b>int urepos</b></p>
<p>Number of used (i.e. non-zero) repository array elements.</p>
<p><b>Repo *installed</b></p>
<p>Pointer to the repo holding the installed packages. You are free to read this attribute, but you should use pool_set_installed() if you want to change it.</p>
<p><b>Solvable *solvables</b></p>
<p>The array of Solvable objects.</p>
<p><b>int nsolvables</b></p>
<p>Number of Solvable objects, i.e. the size of the solvables array. Note that the array may contain freed solvables, in that case the repo pointer of the solvable will be zero.</p>
<p><b>int disttype</b></p>
<p>The distribution type of your system, e.g. DISTTYPE_DEB. You are free to read this attribute, but you should use pool_setdisttype() if you want to change it.</p>
<p><b>Id *whatprovidesdata</b></p>
<p>Multi-purpose Id storage holding zero terminated arrays of Ids. pool_whatprovides() returns an offset into this data.</p>
<p><b>Map *considered</b></p>
<p>Optional bitmap that can make the library ignore solvables. If a bitmap is set, only solvables that have a set bit in the bitmap at their Id are considered usable.</p>
<p><b>int debugmask</b></p>
<p>A mask that defines which debug events should be reported. pool_setdebuglevel() sets this mask.</p>
<p><b>Datapos pos</b></p>
<p>An object storing some position in the repository data. Functions like dataiterator_set_pos() set this object, accessing data with a pseudo solvable Id of SOLVID_POS uses it.</p>
<p><b>Queue pooljobs</b></p>
<p>A queue where fixed solver jobs can be stored. This jobs are automatically added when solver_solve() is called, they are useful to store configuration data like which packages should be multiversion installed.</p> <h2>CREATION AND DESTRUCTION</h2> <pre><b>Pool *pool_create()</b>;</pre> <p>Create a new instance of a pool.</p>
 <pre><b>void pool_free(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Free a pool and all of the data it contains, e.g. the solvables, repositories, strings.</p> <h2>DEBUGGING AND ERROR REPORTING</h2> <h3>Constants</h3>
<p><b>SOLV_FATAL</b></p>
<p>Report the error and call “<a href="/docs/linux/man/1-exit/">exit</a>(1)” afterwards. You cannot mask this level. Reports to stderr instead of stdout.</p>
<p><b>SOLV_ERROR</b></p>
<p>Used to report errors. Reports to stderr instead of stdout.</p>
<p><b>SOLV_WARN</b></p>
<p>Used to report warnings.</p>
<p><b>SOLV_DEBUG_STATS</b></p>
<p>Used to report statistical data.</p>
<p><b>SOLV_DEBUG_RULE_CREATION</b></p>
<p>Used to report information about the solver’s creation of rules.</p>
<p><b>SOLV_DEBUG_PROPAGATE</b></p>
<p>Used to report information about the solver’s unit rule propagation process.</p>
<p><b>SOLV_DEBUG_ANALYZE</b></p>
<p>Used to report information about the solver’s learnt rule generation mechanism.</p>
<p><b>SOLV_DEBUG_UNSOLVABLE</b></p>
<p>Used to report information about the solver dealing with conflicting rules.</p>
<p><b>SOLV_DEBUG_SOLUTIONS</b></p>
<p>Used to report information about the solver creating solutions to solve problems.</p>
<p><b>SOLV_DEBUG_POLICY</b></p>
<p>Used to report information about the solver searching for an optimal solution.</p>
<p><b>SOLV_DEBUG_RESULT</b></p>
<p>Used by the debug functions to output results.</p>
<p><b>SOLV_DEBUG_JOB</b></p>
<p>Used to report information about the job rule generation process.</p>
<p><b>SOLV_DEBUG_SOLVER</b></p>
<p>Used to report information about what the solver is currently doing.</p>
<p><b>SOLV_DEBUG_TRANSACTION</b></p>
<p>Used to report information about the transaction generation and ordering process.</p>
<p><b>SOLV_DEBUG_TO_STDERR</b></p>
<p>Write debug messages to stderr instead of stdout.</p> <h3>Functions</h3> <pre><b>void pool_debug(Pool *</b><i>pool</i><b>, int</b> <i>type</i><b>, const char *</b><i>format</i><b>, ...)</b>;</pre> <p>Report a message of the type <i>type</i>. You can filter debug messages by setting a debug mask.</p>
 <pre><b>void pool_setdebuglevel(Pool *</b><i>pool</i><b>, int</b> <i>level</i><b>)</b>;</pre> <p>Set a predefined debug mask. A higher level generally means more bits in the mask are set, thus more messages are printed.</p>
 <pre><b>void pool_setdebugmask(Pool *</b><i>pool</i><b>, int</b> <i>mask</i><b>)</b>;</pre> <p>Set the debug mask to filter debug messages.</p>
 <pre><b>int pool_error(Pool *</b><i>pool</i><b>, int</b> <i>ret</i><b>, const char *</b><i>format</i><b>, ...)</b>;</pre> <p>Set the pool’s error string. The <i>ret</i> value is simply used as a return value of the function so that you can write code like return pool_error(...);. If the debug mask contains the <b>SOLV_ERROR</b> bit, pool_debug() is also called with the message and type <b>SOLV_ERROR</b>.</p>
 <pre><b>extern char *pool_errstr(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Return the current error string stored in the pool. Like with the libc’s errno value, the string is only meaningful after a function returned an error.</p>
 <pre><b>void pool_setdebugcallback(Pool *</b><i>pool</i><b>, void (*</b><i>debugcallback</i><b>)(Pool *, void *</b><i>data</i><b>, int</b> <i>type</i><b>, const char *</b><i>str</i><b>), void *</b><i>debugcallbackdata</i><b>)</b>;</pre> <p>Set a custom debug callback function. Instead of writing to stdout or stderr, the callback function will be called.</p> <h2>POOL CONFIGURATION</h2> <h3>Constants</h3>
<p><b>DISTTYPE_RPM</b></p>
<p>Used for systems which use rpm as low level package manager.</p>
<p><b>DISTTYPE_DEB</b></p>
<p>Used for systems which use dpkg as low level package manager.</p>
<p><b>DISTTYPE_ARCH</b></p>
<p>Used for systems which use the arch linux package manager.</p>
<p><b>DISTTYPE_HAIKU</b></p>
<p>Used for systems which use haiku packages.</p>
<p><b>POOL_FLAG_PROMOTEEPOCH</b></p>
<p>Promote the epoch of the providing dependency to the requesting dependency if it does not contain an epoch. Used at some time in old rpm versions, modern systems should never need this.</p>
<p><b>POOL_FLAG_FORBIDSELFCONFLICTS</b></p>
<p>Disallow the installation of packages that conflict with themselves. Debian always allows self-conflicting packages, rpm used to forbid them but switched to also allowing them recently.</p>
<p><b>POOL_FLAG_OBSOLETEUSESPROVIDES</b></p>
<p>Make obsolete type dependency match against provides instead of just the name and version of packages. Very old versions of rpm used the name/version, then it got switched to provides and later switched back again to just name/version.</p>
<p><b>POOL_FLAG_IMPLICITOBSOLETEUSESPROVIDES</b></p>
<p>An implicit obsoletes is the internal mechanism to remove the old package on an update. The default is to remove all packages with the same name, rpm-5 switched to also removing packages providing the same name.</p>
<p><b>POOL_FLAG_OBSOLETEUSESCOLORS</b></p>
<p>Rpm’s multilib implementation (used in RedHat and Fedora) distinguishes between 32bit and 64bit packages (the terminology is that they have a different color). If obsoleteusescolors is set, packages with different colors will not obsolete each other.</p>
<p><b>POOL_FLAG_IMPLICITOBSOLETEUSESCOLORS</b></p>
<p>Same as POOL_FLAG_OBSOLETEUSESCOLORS, but used to find out if packages of the same name can be installed in parallel. For current Fedora systems, POOL_FLAG_OBSOLETEUSESCOLORS should be false and POOL_FLAG_IMPLICITOBSOLETEUSESCOLORS should be true (this is the default if FEDORA is defined when libsolv is compiled).</p>
<p><b>POOL_FLAG_NOINSTALLEDOBSOLETES</b></p>
<p>New versions of rpm consider the obsoletes of installed packages when checking for dependency, thus you may not install a package that is obsoleted by some other installed package, unless you also erase the other package.</p>
<p><b>POOL_FLAG_HAVEDISTEPOCH</b></p>
<p>Mandriva added a new field called distepoch that gets checked in version comparison if the epoch/version/release of two packages are the same.</p>
<p><b>POOL_FLAG_NOOBSOLETESMULTIVERSION</b></p>
<p>If a package is installed in multiversionmode, rpm used to ignore both the implicit obsoletes and the obsolete dependency of a package. This was changed to ignoring just the implicit obsoletes, thus you may install multiple versions of the same name, but obsoleted packages still get removed.</p>
<p><b>POOL_FLAG_ADDFILEPROVIDESFILTERED</b></p>
<p>Make the addfileprovides method only add files from the standard locations (i.e. the “bin” and “etc” directories). This is useful if you have only few packages that use non-standard file dependencies, but you still want the fast speed that addfileprovides() generates.</p> <h3>Functions</h3> <pre><b>int pool_setdisttype(Pool *</b><i>pool</i><b>, int</b> <i>disttype</i><b>)</b>;</pre> <p>Set the package type of your system. The disttype is used for example to define package comparison semantics. Libsolv’s default disttype should match the package manager of your system, so you only need to use this function if you want to use the library to solve packaging problems for different systems. The Function returns the old disttype on success, and -1 if the new disttype is not supported. Note that any pool_setarch and pool_setarchpolicy calls need to come after the pool_setdisttype call, as they make use of the noarch/any/all architecture id.</p>
 <pre><b>int pool_set_flag(Pool *</b><i>pool</i><b>, int</b> <i>flag</i><b>, int</b> <i>value</i><b>)</b>;</pre> <p>Set a flag to a new value. Returns the old value of the flag.</p>
 <pre><b>int pool_get_flag(Pool *</b><i>pool</i><b>, int</b> <i>flag</i><b>)</b>;</pre> <p>Get the value of a pool flag. See the constants section about the meaning of the flags.</p>
 <pre><b>void pool_set_rootdir(Pool *</b><i>pool</i><b>, const char *</b><i>rootdir</i><b>)</b>;</pre> <p>Set a specific root directory. Some library functions support a flag that tells the function to prepend the rootdir to file and directory names.</p>
 <pre><b>const char *pool_get_rootdir(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Return the current value of the root directory.</p>
 <pre><b>char *pool_prepend_rootdir(Pool *</b><i>pool</i><b>, const char *</b><i>dir</i><b>)</b>;</pre> <p>Prepend the root directory to the <i>dir</i> argument string. The returned string has been newly allocated and needs to be freed after use.</p>
 <pre><b>char *pool_prepend_rootdir_tmp(Pool *</b><i>pool</i><b>, const char *</b><i>dir</i><b>)</b>;</pre> <p>Same as pool_prepend_rootdir, but uses the pool’s temporary space for allocation.</p>
 <pre><b>void pool_set_installed(Pool *</b><i>pool</i><b>, Repo *</b><i>repo</i><b>)</b>;</pre> <p>Set which repository should be treated as the “installed” repository, i.e. the one that holds information about the installed packages.</p>
 <pre><b>void pool_set_languages(Pool *</b><i>pool</i><b>, const char **</b><i>languages</i><b>, int</b> <i>nlanguages</i><b>)</b>;</pre> <p>Set the language of your system. The library provides lookup functions that return localized strings, for example for package descriptions. You can set an array of languages to provide a fallback mechanism if one language is not available.</p>
 <pre><b>void pool_setarch(Pool *</b><i>pool</i><b>, const char *</b><i>arch</i><b>)</b>;</pre> <p>Set the architecture of your system. The architecture is used to determine which packages are installable and which packages cannot be installed. The <i>arch</i> argument is normally the “machine” value of the “uname” system call.</p>
 <pre><b>void pool_setarchpolicy(Pool *, const char *)</b>;</pre> <p>Set the architecture policy for your system. This is the general version of pool_setarch (in fact pool_setarch calls pool_setarchpolicy internally). See the section about architecture policies for more information.</p>
 <pre><b>void pool_addvendorclass(Pool *</b><i>pool</i><b>, const char **</b><i>vendorclass</i><b>)</b>;</pre> <p>Add a new vendor equivalence class to the system. A vendor equivalence class defines if an installed package of one vendor can be replaced by a package coming from a different vendor. The <i>vendorclass</i> argument must be a NULL terminated array of strings. See the section about vendor policies for more information.</p>
 <pre><b>void pool_setvendorclasses(Pool *</b><i>pool</i><b>, const char **</b><i>vendorclasses</i><b>)</b>;</pre> <p>Set all allowed vendor equivalences. The vendorclasses argument must be an NULL terminated array consisting of all allowed classes concatenated. Each class itself must be NULL terminated, thus the last class ends with two NULL elements, one to finish the class and one to finish the list of classes.</p>
 <pre><b>void pool_set_custom_vendorcheck(Pool *</b><i>pool</i><b>, int (*</b><i>vendorcheck</i><b>)(Pool *, Solvable *, Solvable *))</b>;</pre> <p>Define a custom vendor check mechanism. You can use this if libsolv’s internal vendor equivalence class mechanism does not match your needs.</p>
 <pre><b>void pool_setloadcallback(Pool *</b><i>pool</i><b>, int (*</b><i>cb</i><b>)(Pool *, Repodata *, void *), void *</b><i>loadcbdata</i><b>)</b>;</pre> <p>Define a callback function that gets called when repository metadata needs to be loaded on demand. See the section about on demand loading in the libsolv-repodata manual.</p>
 <pre><b>void pool_setnamespacecallback(Pool *</b><i>pool</i><b>, Id (*</b><i>cb</i><b>)(Pool *, void *,</b> <i>Id</i><b>,</b> <i>Id</i><b>), void *</b><i>nscbdata</i><b>)</b>;</pre> <p>Define a callback function to implement custom namespace support. See the section about namespace dependencies.</p> <h2>ID POOL MANAGEMENT</h2> <h3>Constants</h3>
<p><b>ID_EMPTY</b></p>
<p>The Id of the empty string, it is always Id 1.</p>
<p><b>REL_LT</b></p>
<p>Represents a “&lt;” relation.</p>
<p><b>REL_EQ</b></p>
<p>Represents a “=” relation.</p>
<p><b>REL_GT</b></p>
<p>Represents a “&gt;” relation. You can use combinations of REL_GT, REL_EQ, and REL_LT or-ed together to create any relation you like.</p>
<p><b>REL_AND</b></p>
<p>A boolean AND operation, the “name” and “evr” parts of the relation can be two sub-dependencies. Packages must match both parts of the dependency.</p>
<p><b>REL_OR</b></p>
<p>A boolean OR operation, the “name” and “evr” parts of the relation can be two sub-dependencies. Packages can match any part of the dependency.</p>
<p><b>REL_WITH</b></p>
<p>Like REL_AND, but packages must match both dependencies simultaneously. See the section about boolean dependencies about more information.</p>
<p><b>REL_NAMESPACE</b></p>
<p>A special namespace relation. See the section about namespace dependencies for more information.</p>
<p><b>REL_ARCH</b></p>
<p>An architecture filter dependency. The “name” part of the relation is a sub-dependency, the “evr” part is the Id of an architecture that the matching packages must have (note that this is an exact match ignoring architecture policies).</p>
<p><b>REL_FILECONFLICT</b></p>
<p>An internal file conflict dependency used to represent file conflicts. See the pool_add_fileconflicts_deps() function.</p>
<p><b>REL_COND</b></p>
<p>A conditional dependency, the “name” sub-dependency is only considered if the “evr” sub-dependency is fulfilled. See the section about boolean dependencies about more information.</p>
<p><b>REL_UNLESS</b></p>
<p>A conditional dependency, the “name” sub-dependency is only considered if the “evr” sub-dependency is not fulfilled. See the section about boolean dependencies about more information.</p>
<p><b>REL_COMPAT</b></p>
<p>A compat dependency used in Haiku to represent version ranges. The “name” part is the actual version, the “evr” part is the backwards compatibility version.</p>
<p><b>REL_KIND</b></p>
<p>A pseudo dependency that limits the solvables to a specific kind. The kind is expected to be a prefix of the solvable name, e.g. “patch:foo” would be of kind “patch”. “REL_KIND” is only supported in the selection functions.</p>
<p><b>REL_MULTIARCH</b></p>
<p>A debian multiarch annotation. The most common value for the “evr” part is “any”.</p>
<p><b>REL_ELSE</b></p>
<p>The else part of a “REL_COND” or “REL_UNLESS” dependency. See the section about boolean dependencies.</p>
<p><b>REL_ERROR</b></p>
<p>An illegal dependency. This is useful to encode dependency parse errors.</p> <h3>Functions</h3> <pre><b>Id pool_str2id(Pool *</b><i>pool</i><b>, const char *</b><i>str</i><b>, int</b> <i>create</i><b>)</b>;</pre> <p>Add a string to the pool of unified strings, returning the Id of the string. If <i>create</i> is zero, new strings will not be added to the pool, instead Id 0 is returned.</p>
 <pre><b>Id pool_strn2id(Pool *</b><i>pool</i><b>, const char *</b><i>str</i><b>, unsigned int</b> <i>len</i><b>, int</b> <i>create</i><b>)</b>;</pre> <p>Same as pool_str2id, but only <i>len</i> characters of the string are used. This can be used to add substrings to the pool.</p>
 <pre><b>Id pool_rel2id(Pool *</b><i>pool</i><b>, Id</b> <i>name</i><b>, Id</b> <i>evr</i><b>, int</b> <i>flags</i><b>, int</b> <i>create</i><b>)</b>;</pre> <p>Create a relational dependency from to other dependencies, <i>name</i> and <i>evr</i>, and a <i>flag</i>. See the <b>REL_</b> constants for the supported flags. As with pool_str2id, <i>create</i> defines if new dependencies will get added or Id zero will be returned instead.</p>
 <pre><b>Id pool_id2langid(Pool *</b><i>pool</i><b>, Id</b> <i>id</i><b>, const char *</b><i>lang</i><b>, int</b> <i>create</i><b>)</b>;</pre> <p>Attach a language suffix to a string Id. This function can be used to create language keyname Ids from keynames, it is functional equivalent to converting the <i>id</i> argument to a string, adding a “:” character and the <i>lang</i> argument to the string and then converting the result back into an Id.</p>
 <pre><b>const char *pool_id2str(const Pool *</b><i>pool</i><b>, Id</b> <i>id</i><b>)</b>;</pre> <p>Convert an Id back into a string. If the Id is a relational Id, the “name” part will be converted instead.</p>
 <pre><b>const char *pool_id2rel(const Pool *</b><i>pool</i><b>, Id</b> <i>id</i><b>)</b>;</pre> <p>Return the relation string of a relational Id. Returns an empty string if the passed Id is not a relation.</p>
 <pre><b>const char *pool_id2evr(const Pool *</b><i>pool</i><b>, Id</b> <i>id</i><b>)</b>;</pre> <p>Return the “evr” part of a relational Id as string. Returns an empty string if the passed Id is not a relation.</p>
 <pre><b>const char *pool_dep2str(Pool *</b><i>pool</i><b>, Id</b> <i>id</i><b>)</b>;</pre> <p>Convert an Id back into a string. If the passed Id belongs to a relation, a string representing the relation is returned. Note that in that case the string is allocated on the pool’s temporary space.</p>
 <pre><b>void pool_freeidhashes(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Free the hashes used to unify strings and relations. You can use this function to save memory if you know that you will no longer create new strings and relations.</p> <h2>SOLVABLE FUNCTIONS</h2> <pre><b>Solvable *pool_id2solvable(const Pool *</b><i>pool</i><b>, Id</b> <i>p</i><b>)</b>;</pre> <p>Convert a solvable Id into a pointer to the solvable data. Note that the pointer may become invalid if new solvables are created or old solvables deleted, because the array storing all solvables may get reallocated.</p>
 <pre><b>Id pool_solvable2id(const Pool *</b><i>pool</i><b>, Solvable *</b><i>s</i><b>)</b>;</pre> <p>Convert a pointer to the solvable data into a solvable Id.</p>
 <pre><b>const char *pool_solvid2str(Pool *</b><i>pool</i><b>, Id</b> <i>p</i><b>)</b>;</pre> <p>Return a string representing the solvable with the Id <i>p</i>. The string will be some canonical representation of the solvable, usually a combination of the name, the version, and the architecture.</p>
 <pre><b>const char *pool_solvable2str(Pool *</b><i>pool</i><b>, Solvable *</b><i>s</i><b>)</b>;</pre> <p>Same as pool_solvid2str, but instead of the Id, a pointer to the solvable is passed.</p> <h2>DEPENDENCY MATCHING</h2> <h3>Constants</h3>
<p><b>EVRCMP_COMPARE</b></p>
<p>Compare all parts of the version, treat missing parts as empty strings.</p>
<p><b>EVRCMP_MATCH_RELEASE</b></p>
<p>A special mode for rpm version string matching. If a version misses a release part, it matches all releases. In that case the special values “-2” and “2” are returned, depending on which of the two versions did not have a release part.</p>
<p><b>EVRCMP_MATCH</b></p>
<p>A generic match, missing parts always match.</p>
<p><b>EVRCMP_COMPARE_EVONLY</b></p>
<p>Only compare the epoch and the version parts, ignore the release part.</p> <h3>Functions</h3> <pre><b>int pool_evrcmp(const Pool *</b><i>pool</i><b>, Id</b> <i>evr1id</i><b>, Id</b> <i>evr2id</i><b>, int</b> <i>mode</i><b>)</b>;</pre> <p>Compare two version Ids, return -1 if the first version is less than the second version, 0 if they are identical, and 1 if the first version is bigger than the second one.</p>
 <pre><b>int pool_evrcmp_str(const Pool *</b><i>pool</i><b>, const char *</b><i>evr1</i><b>, const char *</b><i>evr2</i><b>, int</b> <i>mode</i><b>)</b>;</pre> <p>Same as pool_evrcmp(), but uses strings instead of Ids.</p>
 <pre><b>int pool_evrmatch(const Pool *</b><i>pool</i><b>, Id</b> <i>evrid</i><b>, const char *</b><i>epoch</i><b>, const char *</b><i>version</i><b>, const char *</b><i>release</i><b>)</b>;</pre> <p>Match a version Id against an epoch, a version and a release string. Passing NULL means that the part should match everything.</p>
 <pre><b>int pool_match_dep(Pool *</b><i>pool</i><b>, Id</b> <i>d1</i><b>, Id</b> <i>d2</i><b>)</b>;</pre> <p>Returns “1” if the dependency <i>d1</i> (the provider) is matched by the dependency <i>d2</i>, otherwise “0” is returned. For two dependencies to match, both the “name” parts must match and the version range described by the “evr” parts must overlap.</p>
 <pre><b>int pool_match_nevr(Pool *</b><i>pool</i><b>, Solvable *</b><i>s</i><b>, Id</b> <i>d</i><b>)</b>;</pre> <p>Like pool_match_dep, but the provider is the &quot;self-provides&quot; dependency of the Solvable <i>s</i>, i.e. the dependency “s→name = s→evr”.</p>
 <pre><b>int pool_satisfieddep_map(Pool *</b><i>pool</i><b>, const Map *</b><i>map</i><b>, Id</b> <i>dep</i><b>)</b>;</pre> <p>Returns “1” if the dependency <i>dep</i> is satisfied by the packages specified in <i>map</i>, otherwise “0” is returned.</p> <h2>WHATPROVIDES INDEX</h2> <pre><b>void pool_createwhatprovides(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Create an index that maps dependency Ids to sets of packages that provide the dependency.</p>
 <pre><b>void pool_freewhatprovides(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Free the whatprovides index to save memory.</p>
 <pre><b>Id pool_whatprovides(Pool *</b><i>pool</i><b>, Id</b> <i>d</i><b>)</b>;</pre> <p>Return an offset into the Pool’s whatprovidesdata array. The solvables with the Ids stored starting at that offset provide the dependency <i>d</i>. The solvable list is zero terminated.</p>
 <pre><b>Id *pool_whatprovides_ptr(Pool *</b><i>pool</i><b>, Id</b> <i>d</i><b>)</b>;</pre> <p>Instead of returning the offset, return the pointer to the Ids stored at that offset. Note that this pointer has a very limit validity time, as any call that adds new values to the whatprovidesdata area may reallocate the array.</p>
 <pre><b>Id pool_queuetowhatprovides(Pool *</b><i>pool</i><b>, Queue *</b><i>q</i><b>)</b>;</pre> <p>Add the contents of the Queue <i>q</i> to the end of the whatprovidesdata array, returning the offset into the array.</p>
 <pre><b>void pool_addfileprovides(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Some package managers like rpm allow dependencies on files contained in other packages. To allow libsolv to deal with those dependencies in an efficient way, you need to call the addfileprovides method after creating and reading all repositories. This method will scan all dependency for file names and then scan all packages for matching files. If a filename has been matched, it will be added to the provides list of the corresponding package.</p>
 <pre><b>void pool_addfileprovides_queue(Pool *</b><i>pool</i><b>, Queue *</b><i>idq</i><b>, Queue *</b><i>idqinst</i><b>)</b>;</pre> <p>Same as pool_addfileprovides, but the added Ids are returned in two Queues, <i>idq</i> for all repositories except the one containing the “installed” packages, <i>idqinst</i> for the latter one. This information can be stored in the meta section of the repositories to speed up the next time the repository is loaded and addfileprovides is called</p>
 <pre><b>void pool_set_whatprovides(</b><i>pool</i><b>, Id</b> <i>id</i><b>, Id</b> <i>offset</i><b>)</b>;</pre> <p>Manually set an entry in the whatprovides index. You’ll never do this for package dependencies, as those entries are created by calling the pool_createwhatprovides() function. But this function is useful for namespace provides if you do not want to use a namespace callback to lazily set the provides. The offset argument is a offset in the whatprovides array, thus you can use “1” as a false value and “2” as true value.</p>
 <pre><b>void pool_flush_namespaceproviders(Pool *</b><i>pool</i><b>, Id</b> <i>ns</i><b>, Id</b> <i>evr</i><b>)</b>;</pre> <p>Clear the cache of the providers for namespace dependencies matching namespace <i>ns</i>. If the <i>evr</i> argument is non-zero, the namespace dependency for exactly that dependency is cleared, otherwise all matching namespace dependencies are cleared. See the section about Namespace dependencies for further information.</p>
 <pre><b>void pool_add_fileconflicts_deps(Pool *</b><i>pool</i><b>, Queue *</b><i>conflicts</i><b>)</b>;</pre> <p>Some package managers like rpm report conflicts when a package installation overwrites a file of another installed package with different content. As file content information is not stored in the repository metadata, those conflicts can only be detected after the packages are downloaded. Libsolv provides a function to check for such conflicts, pool_findfileconflicts(). If conflicts are found, they can be added as special <b>REL_FILECONFLICT</b> provides dependencies, so that the solver will know about the conflict when it is re-run.</p> <h2>UTILITY FUNCTIONS</h2> <pre><b>char *pool_alloctmpspace(Pool *</b><i>pool</i><b>, int</b> <i>len</i><b>)</b>;</pre> <p>Allocate space on the pool’s temporary space area. This space has a limited lifetime, it will be automatically freed after a fixed amount (currently 16) of other pool_alloctmpspace() calls are done.</p>
 <pre><b>void pool_freetmpspace(Pool *</b><i>pool</i><b>, const char *</b><i>space</i><b>)</b>;</pre> <p>Give the space allocated with pool_alloctmpspace back to the system. You do not have to use this function, as the space is automatically reclaimed, but it can be useful to extend the lifetime of other pointers to the pool’s temporary space area.</p>
 <pre><b>const char *pool_bin2hex(Pool *</b><i>pool</i><b>, const unsigned char *</b><i>buf</i><b>, int</b> <i>len</i><b>)</b>;</pre> <p>Convert some binary data to hexadecimal, returning a string allocated in the pool’s temporary space area.</p>
 <pre><b>char *pool_tmpjoin(Pool *</b><i>pool</i><b>, const char *</b><i>str1</i><b>, const char *</b><i>str2</i><b>, const char *</b><i>str3</i><b>)</b>;</pre> <p>Join three strings and return the result in the pool’s temporary space area. You can use NULL arguments if you just want to join less strings.</p>
 <pre><b>char *pool_tmpappend(Pool *</b><i>pool</i><b>, const char *</b><i>str1</i><b>, const char *</b><i>str2</i><b>, const char *</b><i>str3</i><b>)</b>;</pre> <p>Like pool_tmpjoin(), but if the first argument is the last allocated space in the pool’s temporary space area, it will be replaced with the result of the join and no new temporary space slot will be used. Thus you can join more than three strings by a combination of one pool_tmpjoin() and multiple pool_tmpappend() calls. Note that the <i>str1</i> pointer is no longer usable after the call.</p> <h2>DATA LOOKUP</h2> <h3>Constants</h3>
<p><b>SOLVID_POS</b></p>
<p>Use the data position stored in the pool for the lookup instead of looking up the data of a solvable.</p>
<p><b>SOLVID_META</b></p>
<p>Use the data stored in the meta section of a repository (or repodata area) instead of looking up the data of a solvable. This constant does not work for the pool’s lookup functions, use it for the repo’s or repodata’s lookup functions instead. It’s just listed for completeness.</p> <h3>Functions</h3> <pre><b>const char *pool_lookup_str(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>;</pre> <p>Return the string value stored under the attribute <i>keyname</i> in solvable <i>solvid</i>.</p>
 <pre><b>unsigned long long pool_lookup_num(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, unsigned long long</b> <i>notfound</i><b>)</b>;</pre> <p>Return the 64bit unsigned number stored under the attribute <i>keyname</i> in solvable <i>solvid</i>. If no such number is found, the value of the <i>notfound</i> argument is returned instead.</p>
 <pre><b>Id pool_lookup_id(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>;</pre> <p>Return the Id stored under the attribute <i>keyname</i> in solvable <i>solvid</i>.</p>
 <pre><b>int pool_lookup_idarray(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Queue *</b><i>q</i><b>)</b>;</pre> <p>Fill the queue <i>q</i> with the content of the Id array stored under the attribute <i>keyname</i> in solvable <i>solvid</i>. Returns “1” if an array was found, otherwise the queue will be empty and “0” will be returned.</p>
 <pre><b>int pool_lookup_void(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>;</pre> <p>Returns “1” if a void value is stored under the attribute <i>keyname</i> in solvable <i>solvid</i>, otherwise “0”.</p>
 <pre><b>const char *pool_lookup_checksum(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Id *</b><i>typep</i><b>)</b>;</pre> <p>Return the checksum that is stored under the attribute <i>keyname</i> in solvable <i>solvid</i>. The type of the checksum will be returned over the <i>typep</i> pointer. If no such checksum is found, NULL will be returned and the type will be set to zero. Note that the result is stored in the Pool’s temporary space area.</p>
 <pre><b>const unsigned char *pool_lookup_bin_checksum(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Id *</b><i>typep</i><b>)</b>;</pre> <p>Return the checksum that is stored under the attribute <i>keyname</i> in solvable <i>solvid</i>. Returns the checksum as binary data, you can use the returned type to calculate the length of the checksum. No temporary space area is needed.</p>
 <pre><b>const char *pool_lookup_deltalocation(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, unsigned int *</b><i>medianrp</i><b>)</b>;</pre> <p>This is a utility lookup function to return the delta location for a delta rpm. As solvables cannot store deltas, you have to use SOLVID_POS as argument and set the Pool’s datapos pointer to point to valid delta rpm data.</p>
 <pre><b>void pool_search(Pool *</b><i>pool</i><b>, Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, const char *</b><i>match</i><b>, int</b> <i>flags</i><b>, int (*</b><i>callback</i><b>)(void *</b><i>cbdata</i><b>, Solvable *</b><i>s</i><b>, Repodata *</b><i>data</i><b>, Repokey *</b><i>key</i><b>, KeyValue *</b><i>kv</i><b>), void *</b><i>cbdata</i><b>)</b>;</pre> <p>Perform a search on all data stored in the pool. You can limit the search area by using the <i>solvid</i> and <i>keyname</i> arguments. The values can be optionally matched against the <i>match</i> argument, use NULL if you do not want this matching. See the Dataiterator manpage about the possible matches modes and the <i>flags</i> argument. For all (matching) values, the callback function is called with the <i>cbdata</i> callback argument and the data describing the value.</p> <h2>JOB AND SELECTION FUNCTIONS</h2>
<p>A Job consists of two Ids, <i>how</i> and <i>what</i>. The <i>how</i> part describes the action, the job flags, and the selection method while the <i>what</i> part is in input for the selection. A Selection is a queue consisting of multiple jobs (thus the number of elements in the queue must be a multiple of two). See the Solver manpage for more information about jobs.</p>
 <pre><b>const char *pool_job2str(Pool *</b><i>pool</i><b>, Id</b> <i>how</i><b>, Id</b> <i>what</i><b>, Id</b> <i>flagmask</i><b>)</b>;</pre> <p>Convert a job into a string. Useful for debugging purposes. The <i>flagmask</i> can be used to mask the flags of the job, use “0” if you do not want to see such flags, “-1” to see all flags, or a combination of the flags you want to see.</p>
 <pre><b>void pool_job2solvables(Pool *</b><i>pool</i><b>, Queue *</b><i>pkgs</i><b>, Id</b> <i>how</i><b>, Id</b> <i>what</i><b>)</b>;</pre> <p>Return a list of solvables that the specified job selects.</p>
 <pre><b>int pool_isemptyupdatejob(Pool *</b><i>pool</i><b>, Id</b> <i>how</i><b>, Id</b> <i>what</i><b>)</b>;</pre> <p>Return “1” if the job is an update job that does not work with any installed package, i.e. the job is basically a no-op. You can use this to turn no-op update jobs into install jobs (as done by package managers like “zypper”).</p>
 <pre><b>const char *pool_selection2str(Pool *</b><i>pool</i><b>, Queue *</b><i>selection</i><b>, Id</b> <i>flagmask</i><b>)</b>;</pre> <p>Convert a selection into a string. Useful for debugging purposes. See the pool_job2str() function for the <i>flagmask</i> argument.</p> <h2>ODDS AND ENDS</h2> <pre><b>void pool_freeallrepos(Pool *</b><i>pool</i><b>, int</b> <i>reuseids</i><b>)</b>;</pre> <p>Free all repos from the pool (including all solvables). If <i>reuseids</i> is true, all Ids of the solvables are free to be reused the next time solvables are created.</p>
 <pre><b>void pool_clear_pos(Pool *</b><i>pool</i><b>)</b>;</pre> <p>Clear the data position stored in the pool.</p> <h2>ARCHITECTURE POLICIES</h2>
<p>An architecture policy defines a list of architectures that can be installed on the system, and also the relationship between them (i.e. the ordering). Architectures can be delimited with three different characters:</p>
<p><b>':'</b></p>
<p>No relationship between the architectures. A package of one architecture can not be replaced with one of the other architecture.</p>
<p><b>'&gt;'</b></p>
<p>The first architecture is better than the second one. An installed package of the second architecture may be replaced with one from the first architecture and vice versa. The solver will select the better architecture if the versions are the same.</p>
<p><b>'='</b></p>
<p>The two architectures are freely exchangeable. Used to define aliases for architectures.</p>
<p>An example would be 'x86_64:i686=athlon&gt;i586'. This means that x86_64 packages can only be replaced by other x86_64 packages, i686 packages can be replaced by i686 and i586 packages (but i686 packages will be preferred) and athlon is another name for the i686 architecture.</p>
<p>You can turn off the architecture replacement checks with the Solver’s SOLVER_FLAG_ALLOW_ARCHCHANGE flag.</p> <h2>VENDOR POLICIES</h2>
<p>Different vendors often compile packages with different features, so Libsolv only replace installed packages of one vendor with packages coming from the same vendor. Also, while the version of a package is normally defined by the upstream project, the release part of the version is set by the vendor’s package maintainer, so it’s not meaningful to do version comparisons for packages coming from different vendors.</p>
<p>Vendor in this case means the SOLVABLE_VENDOR string stored in each solvable. Sometimes a vendor changes names, or multiple vendors form a group that coordinate their package building, so libsolv offers a way to define that a group of vendors are compatible. You do that be defining vendor equivalence classes, packages from a vendor from one class may be replaced with packages from all the other vendors in the class.</p>
<p>There can be multiple equivalence classes, the set of allowed vendor changes for an installed package is calculated by building the union of all of the equivalence classes the vendor of the installed package is part of.</p>
<p>You can turn off the vendor replacement checks with the Solver’s SOLVER_FLAG_ALLOW_VENDORCHANGE flag.</p> <h2>BOOLEAN DEPENDENCIES</h2>
<p>Boolean Dependencies allow building complex expressions from simple dependencies. Note that depending on the package manager only a subset of those may be useful. For example, debian currently only allows an &quot;OR&quot; expression.</p>
<p><b>REL_OR</b></p>
<p>The expression is true if either the first dependency or the second one is true. This is useful for package dependencies like “Requires”, where you can specify that either one of the packages need to be installed.</p>
<p><b>REL_AND</b></p>
<p>The expression is true if both dependencies are true. The packages fulfilling the dependencies may be different, i.e. “Supplements: perl REL_AND python” is true if both a package providing perl and a package providing python are installed.</p>
<p><b>REL_WITH</b></p>
<p>The expression is true if both dependencies are true and are fulfilled by the same package. Thus “Supplements: perl REL_WITH python” would only be true if a package is installed that provides both dependencies (some kind of multi-language interpreter).</p>
<p><b>REL_COND</b></p>
<p>The expression is true if the first dependency is true or the second dependency is false. “A REL_COND B” is equivalent to “A REL_OR (NOT B)” (except that libsolv does not expose “NOT”).</p>
<p><b>REL_UNLESS</b></p>
<p>The expression is true if the first dependency is true and the second dependency is false. “A REL_UNLESS B” is equivalent to “A REL_AND (NOT B)” (except that libsolv does not expose “NOT”).</p>
<p><b>REL_ELSE</b></p>
<p>The “else” part of a “REL_COND” or “REL_UNLESS” dependency. It has to be directly in the evr part of the condition, e.g. “foo REL_COND (bar REL_ELSE baz)”. For “REL_COND” this is equivalent to writing “(foo REL_COND bar) REL_AND (bar REL_OR baz)”. For “REL_UNLESS” this is equivalent to writing “(foo REL_UNLESS bar) REL_OR (bar REL_AND baz)”.</p>
<p>Each sub-dependency of a boolean dependency can in turn be a boolean dependency, so you can chain them to create complex dependencies.</p> <h2>NAMESPACE DEPENDENCIES</h2>
<p>Namespace dependencies can be used to implement dependencies on attributes external to libsolv. An example would be a dependency on the language set by the user. This types of dependencies are usually only used for “Conflicts” or “Supplements” dependencies, as the underlying package manager does not know how to deal with them.</p>
<p>If the library needs to evaluate a namespace dependency, it calls the namespace callback function set in the pool. The callback function can return a set of packages that “provide” the dependency. If the dependency is provided by the system, the returned set should consist of just the system solvable (Solvable Id 1).</p>
<p>The returned set of packages must be returned as offset into the whatprovidesdata array. You can use the pool_queuetowhatprovides function to convert a queue into such an offset. To ease programming the callback function, the return values “0” and “1” are not interpreted as an offset. “0” means that no package is in the return set, “1” means that just the system solvable is in the set.</p>
<p>The returned set is cached, so that for each namespace dependency the callback is just called once. If you need to flush the cache (maybe because the user has selected a different language), use the pool_flush_namespaceproviders() function.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
