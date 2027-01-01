---
title: "filesystem(3)"
name: "filesystem"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filesystem/"
description: "FBB::Filesystem – class offering std::filesystem facilities"
---

<p>FBB::Filesystem – class offering std::filesystem facilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/filesystem&gt;
Linking option: -lbobcat</code></pre><p>This header file also includes the std::chrono header file.</p><h2>DESCRIPTION</h2>
<p>The Bobcat class <b>FileSystem</b> is a plain wrapper around the facilities offered by the <b>C++</b> <i>std::filesystem</i> namespace. <b>FileSystem</b> was developed because the use of the <i>std::filesystem</i> facilities is considered overly complex: too many free functions having signatures resembling <b>C</b>, and therefore not object-based. Its <i>std::filesystem::path</i> type offers several nice features which are then usable via the <i>path</i> member functions, but functions manipulating the file system aren’t members, but are defined as free functions requiring <i>path</i> arguments.</p>
<p>The class <b>FileSystem</b> offers almost all <i>std::filesystem</i> facilities via its member functions. Except for some (static) members all facilities operate on data stored inside <b>FileSystem</b> objects.</p>
<p>The class <b>FileSystem</b> is an extensive class: over-all it contains about 60 constructors, operators and members. It’ll probably take a while before a mental picture of what the class offers has been attained, but at least it embeds all components of the <i>std::filesystem</i> namespace.</p>
<p>Note:</p>
<dl> 
<dt>o</dt> 
<dd>The class <b>FileSystem</b> uses <i>std::chrono::file_clock</i>, which is available since the <i>C++-2a</i> standard: specify the <i>--std=c++2a</i> (or more recent) compiler option when using <b>FileSystem</b>.  </dd>
</dl> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><i>FBB::FS</i> - internally used only, covered in this man-page</p> <h2>TYPEDEFS AND ENUMS</h2>
<p><b>Typedefs:</b></p>
<dl> 
<dt>o</dt> 
<dd><b>DirEntry</b> - <i>std::filesystem::directory_entry</i></dd> 
<dt>o</dt> 
<dd><b>DirIter</b> - <i>std::filesystem::directory_iterator</i></dd> 
<dt>o</dt> 
<dd><b>EC</b> - <i>std::error_code</i></dd> 
<dt>o</dt> 
<dd><b>FileClock</b> - <i>std::chrono::file_clock</i></dd> 
<dt>o</dt> 
<dd><b>FileType</b> - <i>std::filesystem::file_type</i></dd> 
<dt>o</dt> 
<dd><b>Path</b> - <i>std::filesystem::path</i></dd> 
<dt>o</dt> 
<dd><b>Perms</b> - <i>std::filesystem::perms</i></dd> 
<dt>o</dt> 
<dd><b>RecursiveIter</b> - <i>std::filesystem::recursive_directory_iterator</i></dd> 
<dt>o</dt> 
<dd><b>FileStatus</b> - <i>std::filesystem::file_status</i></dd> 
<dt>o</dt> 
<dd><b>SystemClock</b> - <i>std::chrono::system_clock</i>  </dd>
</dl>
<p><b>FSOptions:</b></p>
<dl> 
<dt>o</dt> 
<dd><b>enum FSOptions</b>: <br/> contains the following values, inherited by <i>FileSystem</i>. Options up to <i>CP_MASK</i> are primarily used by the <i>copy</i> member, options beyond <i>CP_MASK</i> are used by <i>setPermissions</i>: <pre>    NEW             copy is only performed if the destination 
                    doesn’t yet exist
    REPLACE         copy is only performed if the destination 
                    exists but it is replaced  
    UPDATE          copy is only performed if the destination 
                    is older than the filesystem entry to copy
    RECURSIVE       directories are recursively copied; can be
                    combined with CP_SYMLINKS, SKIP_SYMLINKS, 
                    ONLY_DIRS
    CP_SYMLINKS     symlinks are copied as symlinks
    SKIP_SYMLINKS   symlinks are ignored
    ONLY_DIRS       only the directory structure is copied
                    other entries in directories are ignored
    SYMLINK         with copy: define a symlink to the current 
                    entry
    HARDLINK        with copy: define a hard link to the current 
                    entry
    FILE            with copy: only files are processed, not 
                    directories
    CP_SYMLINK      copies a symlink to a symlink
    NEW_SYMLINK     defines a non-existing (directory) symlink
    NEW_LINK        create_hard-link
    CP_MASK         all the above enum values
    RESET           replace the current permissions
    ADD             add to the current permissions
    REMOVE          remove the specified permissions
 </pre>  </dd>
</dl>
<p>All bit-wise operators are available for <b>FSOptions</b> values.</p> <h2>STATIC DATA MEMBER</h2>
<p>The class <i>FileSystem</i> defines one static data member: <i>std::error_code s_errorCode</i>. All <i>FileSystem</i> objects can use this <i>error_code</i> object after calling their function call operator. E.g.,</p>
<pre>    FileSystem fs;
    fs();
 </pre>
<p>Once <i>fs()</i> has been called members called by <i>fs</i> accepting <i>error_code</i> arguments receive <i>s_error_code</i> as their argument. It’s also possible to use other <i>error_code</i> objects, or not to use <i>error_code</i> arguments (which is the default). See also the description of the function call operator below.</p> <h2>CONSTRUCTORS</h2>
<p><i>Path</i> arguments can also be arguments of types from which <i>Path</i> objects can be constructed (e.g., <i>std::string, char const *</i>, raw string literal).</p>
<p><i>FileSystem</i> objects contain two data members: a <i>Path</i> and an <i>EC *</i>. When <i>FileSystem</i> objects are initialized their <i>EC *</i> is set to 0.</p>
<dl> 
<dt>o</dt> 
<dd><b>Filesystem()</b>: <br/> The default constructor constructs an empty object, not using the class’s static <i>s_errorCode</i> object;</dd> 
<dt>o</dt> 
<dd><b>Filesystem(Path const &amp;path, bool useEC = true)</b>: <br/> The object is initialized with a copy of <i>path</i>. By default <i>useEC</i> <i>== true</i>, in which case it uses the class’s static <i>s_errorCode</i> object;</dd> 
<dt>o</dt> 
<dd><b>Filesystem(Path &amp;&amp;path, EC &amp;ec)</b>: <br/> The object is initialized with a copy of <i>path</i>, passing <i>ec</i> to members supporting <i>EC</i> arguments;</dd> 
<dt>o</dt> 
<dd><b>Filesystem(Path const &amp;tmp, bool useEC = true)</b>: <br/> The object moves <i>tmp</i> to its internal <i>path</i>. By default <i>useEC</i> <i>== true</i>, in which case it uses the class’s static <i>s_errorCode</i> object;</dd> 
<dt>o</dt> 
<dd><b>Filesystem(Path &amp;&amp;tmp, EC &amp;ec)</b>: <br/> The object moves <i>tmp</i> to its internal <i>path</i>, passing <i>ec</i> to members supporting <i>EC</i> arguments.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available. The newly constructed or assigned object use the same <i>EC</i> specification as their source (right-hand side) objects.</p> <h2>OVERLOADED OPERATORS</h2>
<p><i>Type</i> arguments can be arguments of type <i>FileSystem, Path</i> or types from which <i>Path</i> objects can be constructed (e.g., <i>std::string, char</i> <i>const *</i>, raw string literal).</p>
<dl> 
<dt>o</dt> 
<dd><b>std::istream &amp;operator&gt;&gt;(std::istream &amp;in, FileSystem &amp;rhs)</b>: <br/> extracts a <i>path</i> specification from <i>in</i>, and initializes <i>rhs</i> with the extracted path;</dd> 
<dt>o</dt> 
<dd><b>std::ostream &amp;operator&lt;&lt;(std::ostream &amp;out, FileSystem const &amp;rhs)</b>: <br/> inserts the object’s <i>path</i> into <i>out</i>;</dd> 
<dt>o</dt> 
<dd><b>bool operator==(FileSystem const &amp;lhs, FileSystem const &amp;rhs)</b>: <br/> returns <i>true</i> if <i>lhs</i> and <i>rhs</i> refer to the same file system entry. An exception is thrown if at least one argument doesn’t refer to an existing file system entry and the <i>lhs</i> operand hasn’t specified an <i>EC</i> (see <i>operator()()</i> below). This operator calls the member <i>sameAs</i> for its <i>lhs</i> argument;</dd> 
<dt>o</dt> 
<dd><b>FileSystem &amp;operator/=(Type const &amp;arg)</b>: <br/> <i>arg</i> is appended to the object’s <i>path</i> data member. If the <i>path</i> data member did not already end in <i>’/’</i> then <i>/arg</i> is appended;</dd> 
<dt>o</dt> 
<dd><b>FileSystem &amp;operator+=(Type const &amp;arg)</b>: <br/> <i>arg</i> is appended to the object’s <i>path</i> data member;</dd> 
<dt>o</dt> 
<dd><b>FileSystem [const] &amp;operator()(EC &amp;ec = s_errorCode) [const]</b>: <br/> this operator activates passing <i>EC</i> arguments to member function accepting such arguments. By calling this operator without argument member functions receive <i>FileSystem’s s_errorCode</i>. Alternatively another (e.g., local) <i>error_code</i> object can be specified which will then be passed to members accepting <i>error_code</i> arguments. Example: <pre>    std::error_code ec;
    FileSystem fs;
    fs(ec);
 </pre> Using <i>EC</i> arguments is configured separately for each <i>FileSystem</i> object. The member <i>noEC</i> can be used to suppress passing <i>EC</i> arguments to <i>std::filesystem</i> functions;  </dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p><i>Type</i> arguments can be arguments of type <i>FileSystem, Path</i> or types from which <i>Path</i> objects can be constructed (e.g., <i>std::string, char</i> <i>const *</i>, raw string literal).</p>
<p>All members can use <i>EC</i> objects to prevent exceptions being thrown when the members cannot perform their tasks.</p>
<dl> 
<dt>o</dt> 
<dd><b>FileSystem absolute() const</b>: <br/> returns a <i>FileSystem</i> object containing the absolute path of the calling object’s <i>Path</i>, which does not have to exist. Relative directory specifications are kept: <i>absolute</i> simply prefixes the current working directory to the calling object’s <i>Path</i>;</dd> 
<dt>o</dt> 
<dd><b>FileSystem canonical() const</b>: <br/> returns a <i>FileSystem</i> object containing the canonical absolute path of the calling object’s <i>Path</i>, from which all relative specifications have been removed. <i>Path</i> must refer to an existing file system entry;</dd> 
<dt>o</dt> 
<dd><b>bool copy(Type const &amp;dest, FSOptions cpOptions = DEFAULT)</b>: <br/> copies the object’s file system entry to <i>dest</i>. It is covered in detail in the section <b>COPYING FILE SYSTEM ENTRIES</b> below;</dd> 
<dt>o</dt> 
<dd><b>uintmax_t count() const</b>: <br/> returns the number of hard-link counts of the calling <i>FileSystem</i> object. The file system entry must exist;</dd> 
<dt>o</dt> 
<dd><b>char const *c_str() const</b>: <br/> returns the calling object’s <i>PATH</i> specification as a NTBS;</dd> 
<dt>o</dt> 
<dd><b>static FileSystem cwd([EC &amp;ec])</b>: <br/> this static member returns the current working directory (cwd). If the cwd cannot be determined then an exception is thrown, unless an <i>EC</i> argument is specified, in which case the <i>EC</i> argument provides information about the failure;</dd> 
<dt>o</dt> 
<dd><b>FileSystem destination() const</b>: <br/> returns a <i>FileSystem</i> object containing the (symlink) destination of the calling object, which must refer to a symlink;</dd> 
<dt>o</dt> 
<dd><b>DirEntry directory() const</b>: <br/> returns a <i>DirEntry</i> for the calling object. The calling object does not have to refer to a directory, and not even to an existing file system entry;</dd> 
<dt>o</dt> 
<dd><b>Ranger&lt;DirIter&gt; dirRange() const</b>: <br/> returns a pair of directory iterators non-recursively visiting all entries referred to by the calling object, which must specify a directory name (see also the member <i>recursiveRange</i>). Example: <pre>    for (auto const &amp;entry: fs.dirRange())
        cout &lt;&lt; entry &lt;&lt; ’\n’;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>static std::error_code &amp;errorCode()</b>: <br/> this static member returns a reference to <i>FileSystem’s</i> static (modifiable) <i>EC</i> data member.</dd> 
<dt>o</dt> 
<dd><b>bool exists() const</b>: <br/> returns <i>true</i> if the current object’s file system entry exists;</dd> 
<dt>o</dt> 
<dd><b>static bool exists(FileStatus status)</b>: <br/> returns <i>true</i> if <i>status</i> indicates that the current file system entry exists (see also the member <i>status</i> below);</dd> 
<dt>o</dt> 
<dd><b>std::string extension() const</b>: <br/> returns the extension (including the initial dot (.) of the calling object);</dd> 
<dt>o</dt> 
<dd><b>FileClock::time_point fcModification() const</b>: <br/> returns the <i>FileClock::time_point</i> of the (existing) file system entry represented by the calling object;</dd> 
<dt>o</dt> 
<dd><b>std::string filename() const</b>: <br/> returns the filename (i.e., the path name from which all but the last element has been removed). If the calling object doesn’t contain a filename (as with <i>./</i> or <i>/</i>) then and empty <i>string</i> is returned;</dd> 
<dt>o</dt> 
<dd><b>bool hasExtension() const</b>: <br/> returns <i>true</i> if the calling object’s <i>Path</i> has an extension;</dd> 
<dt>o</dt> 
<dd><b>bool hasFilename() const</b>: <br/> returns <i>true</i> if the calling object’s <i>Path</i> contains characters after its final <i>/</i> character;</dd> 
<dt>o</dt> 
<dd><b>bool isAbsolute() const</b>: <br/> returns <i>true</i> if the calling object’s <i>Path</i> starts with <i>/</i>;</dd> 
<dt>o</dt> 
<dd><b>bool isRelative() const</b>: <br/> returns <i>true</i> if the calling object’s <i>Path</i> does not start with <i>/</i>;</dd> 
<dt>o</dt> 
<dd><b>bool knownStatus() const</b>: <br/> this member only returns <i>false</i> for <i>std::filesystem::file_status{}</i>. The member <i>status</i> is probably more useful: non-existing entries show status values <i>FileType::not_found</i> or <i>FileType::unknown</i>. <br/> To check for specific statuses the functions <br/> <i>bool is_WHATEVER(file_status status)</i> or <br/> <i>bool is_WHATEVER(path const &amp;entry [, EC &amp;ec])</i> <br/> can also be used;</dd> 
<dt>o</dt> 
<dd><b>bool mkDir() const</b>: <br/> returns <i>true</i> if the (plain) directory name stored in the calling oblect could be created. This member does not create nested sub-directories, but the directory name specified as the last (<i>/</i>-separated) component of the calling object’s <i>Path</i> is created if its parent directories already exist;</dd> 
<dt>o</dt> 
<dd><b>bool mkDir(Type const &amp;reference) const</b>: <br/> same as the previous member, but the created directory receives the same attributes (permissions) as <i>reference</i>;</dd> 
<dt>o</dt> 
<dd><b>bool mkDirs() const</b>: <br/> returns true if the last component of the calling object’s <i>Path</i> could be created and its parent components could either be created or already existed as directories. Only the directories are constructed, not their entries. Use the <i>copy</i> member (see section <i>COPYING</i> <i>FILE SYSTEM ENTRIES</i> below) to copy directories and their file system entries;</dd> 
<dt>o</dt> 
<dd><b>SystemClock::time_point modification() const</b>: <br/> returns the <i>SystemClock::time_point</i> of the (existing) file system entry represented by the calling object;</dd> 
<dt>o</dt> 
<dd><b>FileSystem [const] &amp;noEC() [const]</b>: <br/> if the calling object uses an <i>EC</i>, then the <i>EC</i> won’t be used anymore after calling this member;</dd> 
<dt>o</dt> 
<dd><b>FileSystem parent() const</b>: <br/> returns a <i>FileSystem</i> object initialized with the parent <i>Path</i> of the calling object. The <i>parent</i> is equal to the calling object’s <i>Path</i> from which its <i>filename</i> has been removed (returning an empty object if the calling object merely contains `<i>/</i>’);</dd> 
<dt>o</dt> 
<dd><b>Path const &amp;path() const</b>: <br/> returns the current object’s <i>Path</i> data member. When inserting <i>path()</i> into an <i>ostream</i> <i>Path</i> is surrounded by double quotes. If that’s not required call the <i>string</i> member;</dd> 
<dt>o</dt> 
<dd><b>Perms permissions() const</b>: <br/> returns the permissions of the calling object, which must refer to an existing file system entry. The returned <i>Perms</i> value consists of bitwise or-ed values of the <i>std::filesystem::perms enum class</i>, but can be statically cast to <i>mode_t</i> values which are used as argument to <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2);</dd> 
<dt>o</dt> 
<dd><b>Ranger&lt;[Const]Iter&gt; range() [const]</b>: <br/> returns a pair of iterators visiting all components of the calling object’s <i>Path</i>.Example: <pre>    for (auto const &amp;comp: fs.range())
        cout &lt;&lt; comp &lt;&lt; ’\n’;
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>FileSystem relative() const</b>: <br/> returns a copy of the calling object from which an initial `<i>/</i>’ has been removed;</dd> 
<dt>o</dt> 
<dd><b>bool remove() const</b>: <br/> returns <i>true</i> if the current object’s file system entry has been removed;</dd> 
<dt>o</dt> 
<dd><b>size_t removeAll() const</b>: <br/> returns the number of (recursively) removed file system entries starting at the calling object’s <i>Path</i>. The calling object doesn’t have to specify a directory;</dd> 
<dt>o</dt> 
<dd><b>bool rename(Type const &amp;newName) const</b>: <br/> returns <i>true</i> if the current file system entry could be renamed to <i>newName</i>. The calling object’s <i>Path</i> is not altered;</dd> 
<dt>o</dt> 
<dd><b>bool resize(std::uintmax_t size) const</b>: <br/> returns <i>true</i> if the current file system entry could be resized to <i>size</i>;</dd> 
<dt>o</dt> 
<dd><b>bool sameAs(Type const &amp;other) const</b>: <br/> returns <i>true</i> if <i>other</i> refers to the same file system entry as the calling object. It is called by <i>operator==</i> as its <i>lhs</i> member;</dd> 
<dt>o</dt> 
<dd><b>FileSystem &amp;setCwd()</b>: <br/> changes the current process’s current working directory to the directory specified by the calling object;</dd> 
<dt>o</dt> 
<dd><b>static FileSystem setCwd(Path const &amp;path [, EC &amp;ec])</b>: <br/> this static member changes the current process’s current working directory to the directory specified by its <i>Path</i> argument;</dd> 
<dt>o</dt> 
<dd><b>FileSystem &amp;setExtension(std::string const &amp;ext)</b>: <br/> changes the filename extension of the current object to <i>ext</i>. A dot (<i>.</i>) is used to separate the current object’s <i>stem</i> (see below) and the extension. The resulting file name only has a single dot;</dd> 
<dt>o</dt> 
<dd><b>FileSystem &amp;setFilename(std::string const &amp;newName)</b>: <br/> changes the current object’s file name (including its extension) to <i>newName</i>. If the current object refers to an existing file system entry then that file system entry is kept as-is;</dd> 
<dt>o</dt> 
<dd><b>bool setModification(FBB::DateTime const &amp;time)</b>: <br/> changes the modification time of the current file system entry to the <i>time</i> time-specification;</dd> 
<dt>o</dt> 
<dd><b>bool setModification(SystemClock::time_point const &amp;time)</b>: <br/> changes the modification time of the current file system entry to the <i>time</i> time-specification;</dd> 
<dt>o</dt> 
<dd><b>FileSystem [const] &amp;setPermissions(PermType perms,</b> <b>FSOptions opt = RESET) [const]</b>: <br/> changes the permissions of the current file system entry to <i>perms</i>, which must be statically castable to <i>Perms</i>. Example: <pre>            // change &quot;entry’s&quot; permissions to -rw-------
    FileSystem{ &quot;entry&quot; }.setPermissions(0600); 
 </pre>  </dd> 
<dt>o</dt> 
<dd><b>bool setType(FileType type, bool destination = true)</b>: <br/> it’s unclear what this function is used for. It calls <i>filesystem::(symlink_)status</i>, using <i>symlink_status</i> when called as <i>type(false)</i>. It returns <i>false</i> if <i>type</i> doesn’t match the current file system entry referred, but the type itself isn’t modified;</dd> 
<dt>o</dt> 
<dd><b>uintmax_t size() const</b>: <br/> returns the size in bytes of the current file system entry;</dd> 
<dt>o</dt> 
<dd><b>FileStatus status(bool destination = true) const</b>: <br/> returns the <i>filesystem::status</i> of the current file system entry. If the current object is a symlink and the symlink’s status is requested then call <i>status(false)</i>;</dd> 
<dt>o</dt> 
<dd><b>FileSystem stem() const</b>: <br/> returns the file name of the current object without its extension;</dd> 
<dt>o</dt> 
<dd><b>std::string string() const</b>: <br/> returns the current object’s <i>Path</i> data member as a <i>std::string</i>;</dd> 
<dt>o</dt> 
<dd><b>static FileSystem tmpDir(Type arg [= true])</b>: <br/> this static member returns the file system’s directory which is by default used for temporary files. By default <i>tmpDir</i> uses <i>FileSystem::s_errorCode</i> objct, when calling <i>tmpDir(false)</i> no <i>EC</i> object is used;</dd> 
<dt>o</dt> 
<dd><b>static FileSystem tmpDir(EC &amp;ec)</b>: <br/> this static member returns the file system’s directory using the specified <i>EC</i> object when determining the temporay directory;</dd> 
<dt>o</dt> 
<dd><b>FileType type(bool destination = true) const</b>: <br/> returns the <i>FileType</i> of the current file system entry. If the current object refers to a symlink call <i>type(false)</i> to receive the symlink’s type.  </dd>
</dl> <h2>COPYING FILE SYSTEM ENTRIES</h2>
<p>The member <i>copy(Type const &amp;dest, FSOptions cpOptions = DEFAULT)’s</i> first argument specifies the name of the copied file or directory. It’s second argument specifies the type of the copy-operation. Options can be combined using binary operators (usually <i>bit_or</i>). The following combinations are valid:</p>
<dl> 
<dt>o</dt> 
<dd><i>FILE</i> - unconditionally copies the current entry to <i>dest</i>;</dd> 
<dt>o</dt> 
<dd><i>FILE | NEW</i> - the current entry is copied to <i>dest</i> if <i>dest</i> does not yet exist;</dd> 
<dt>o</dt> 
<dd><i>FILE | REPLACE</i> - the current entry is copied to <i>dest</i> if <i>dest</i> already exists;</dd> 
<dt>o</dt> 
<dd><i>FILE | UPDATE</i> - the current entry is only copied to <i>dest</i> if it is younger than <i>dest</i>;</dd> 
<dt>o</dt> 
<dd><i>CP_SYMLINK</i> - the current entry must be a symlink, <i>dest</i> may not yet exist and becomes a symlink to the same destination as the current entry’s destination;</dd> 
<dt>o</dt> 
<dd><i>NEW_LINK</i> - <i>dest</i> may not yet exist. It becomes a hard-link to the current entry. The current object must exist;</dd> 
<dt>o</dt> 
<dd><i>NEW_SYMLINK</i> - <i>dest</i> may not yet exist. It becomes a symlink to the current entry. If the current entry is itself a symlink then <i>dest</i> becomes a symlink to the current entry, and not to the entry the current object refers to. The current object does not have to be an existing file system entry;</dd> 
<dt>o</dt> 
<dd><i>RECURSIVE</i> - the current entry is recursively copied to <i>dest</i>. If the current entry isn’t a directory then the entry itself is copied as if <i>RECURSIVE</i> was not specified;</dd> 
<dt>o</dt> 
<dd><i>RECURSIVE | CP_SYMLINKS</i> - like using <i>RECURSIVE</i> but existing symlinks are copied as symlinks;</dd> 
<dt>o</dt> 
<dd><i>RECURSIVE | ONLY_DIRS</i> - like using <i>RECURSIVE</i> but only the directory structure is copied;</dd> 
<dt>o</dt> 
<dd><i>RECURSIVE | SKIP_SYMLINKS</i> - like using <i>RECURSIVE</i> but existing symlinks are not copied;  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;string&gt;
#include &lt;exception&gt;
#include &lt;bobcat/filesystem&gt; 
using namespace std;
using namespace FBB;
int main(int argc, char **argv)
{
    if (argc == 1)
    {
        cout &lt;&lt; &quot;1st arg: an existing file\n&quot;
                &quot;2nd arg (optional): a directory owned by the caller\n&quot;;
        return 1;
    }
    FileSystem fs{ argv[1] };
    if (not fs.exists())
        cout &lt;&lt; &quot;No such file &quot; &lt;&lt; argv[1] &lt;&lt; ’\n’;
    else
        cout &lt;&lt; &quot;last modification date of &quot; &lt;&lt; argv[1] &lt;&lt; &quot;: &quot; &lt;&lt; 
                                            fs.modification() &lt;&lt; ’\n’;
    cout &lt;&lt; oct &lt;&lt; &quot;Permissions: 0&quot; &lt;&lt; 
                    static_cast&lt;size_t&gt;(fs.permissions()) &lt;&lt; dec &lt;&lt; ’\n’;
    if (argc &gt; 2)
    {
        cout &lt;&lt; &quot;Entries of &quot; &lt;&lt; argv[2] &lt;&lt; &quot;:\n&quot;;
        FileSystem fs2{ argv[2] };
        for (auto const &amp;entry: fs2.dirRange())
            cout &lt;&lt; &quot;   &quot; &lt;&lt; entry &lt;&lt; ’\n’;
        cout &lt;&lt; fs2.errorCode().message() &lt;&lt; ’\n’;
    }
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/filesystem</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/3-datetime/">datetime</a></b>(3bobcat), <b>ranger</b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
