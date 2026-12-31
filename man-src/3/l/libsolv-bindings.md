---

title: "libsolv-bindings(3)"
name: "libsolv-bindings"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsolv-bindings/"
description: "libsolv-bindings – access libsolv from perl/python/ruby"
---

<p>libsolv-bindings – access libsolv from perl/python/ruby</p> <h2>DESCRIPTION</h2>
<p>Libsolv’s language bindings offer an abstract, object orientated interface to the library. The supported languages are currently perl, python, ruby and tcl. All example code (except in the specifics sections, of course) lists first the “C-ish” interface, then the syntax for perl, python, and ruby (in that order).</p> <h2>PERL SPECIFICS</h2>
<p>Libsolv’s perl bindings can be loaded with the following statement:</p>
 <pre><b>use solv</b>;</pre> <p>Objects are either created by calling the new() method on a class or they are returned by calling methods on other objects.</p>
 <pre>my <i>$pool</i> <b>= solv::Pool-&gt;new()</b>;
my <i>$repo</i> <b>=</b> <i>$pool</i><b>-&gt;add_repo(&quot;my_first_repo&quot;)</b>;</pre> <p>Swig encapsulates all objects as tied hashes, thus the attributes can be accessed by treating the object as standard hash reference:</p>
 <pre><i>$pool</i><b>-&gt;{appdata} = 42</b>;
<b>printf &quot;appdata is %d\n&quot;,</b> <i>$pool</i><b>-&gt;{appdata}</b>;</pre> <p>A special exception to this are iterator objects, they are encapsulated as tied arrays so that it is possible to iterate with a for() statement:</p>
 <pre>my <i>$iter</i> <b>=</b> <i>$pool</i><b>-&gt;solvables_iter()</b>;
<b>for my</b> <i>$solvable</i> <b>(</b><i>@$iter</i><b>) { ... }</b>;</pre> <p>As a downside of this approach, iterator objects cannot have attributes.</p>
<p>If an array needs to be passed to a method it is usually done by reference, if a method returns an array it returns it on the perl stack:</p>
 <pre>my <i>@problems</i> <b>=</b> <i>$solver</i><b>-&gt;solve(\</b><i>@jobs</i><b>)</b>;</pre> <p>Due to a bug in swig, stringification does not work for libsolv’s objects. Instead, you have to call the object’s str() method.</p>
 <pre><b>print</b> <i>$dep</i><b>-&gt;str() . &quot;\</b><i>n</i><b>&quot;</b>;</pre> <p>Swig implements all constants as numeric variables (instead of the more natural constant subs), so don’t forget the leading “$” when accessing a constant. Also do not forget to prepend the namespace of the constant:</p>
 <pre><i>$pool</i><b>-&gt;set_flag($solv::Pool::POOL_FLAG_OBSOLETEUSESCOLORS, 1)</b>;</pre> <h2>PYTHON SPECIFICS</h2>
<p>The python bindings can be loaded with:</p>
 <pre><b>import solv</b></pre> <p>Objects are either created by calling the constructor method for a class or they are returned by calling methods on other objects.</p>
 <pre><i>pool</i> <b>= solv.Pool()</b>
<i>repo</i> <b>=</b> <i>pool</i><b>.add_repo(&quot;my_first_repo&quot;)</b></pre> <p>Attributes can be accessed as usual:</p>
 <pre><i>pool</i><b>.appdata = 42</b>
<b>print &quot;appdata is %d&quot; % (</b><i>pool</i><b>.appdata)</b></pre> <p>Iterators also work as expected:</p>
 <pre><b>for</b> <i>solvable</i> <b>in</b> <i>pool</i><b>.solvables_iter():</b></pre> <p>Arrays are passed and returned as list objects:</p>
 <pre><i>jobs</i> <b>= []</b>
<i>problems</i> <b>=</b> <i>solver</i><b>.solve(</b><i>jobs</i><b>)</b></pre> <p>The bindings define stringification for many classes, some also have a <i>repr</i> method to ease debugging.</p>
 <pre><b>print</b> <i>dep</i>
<b>print repr(</b><i>repo</i><b>)</b></pre> <p>Constants are attributes of the corresponding classes:</p>
 <pre><i>pool</i><b>.set_flag(solv.Pool.POOL_FLAG_OBSOLETEUSESCOLORS, 1)</b>;</pre> <h2>RUBY SPECIFICS</h2>
<p>The ruby bindings can be loaded with:</p>
 <pre><b>require 'solv'</b></pre> <p>Objects are either created by calling the new method on a class or they are returned by calling methods on other objects. Note that all classes start with an uppercase letter in ruby, so the class is called “Solv”.</p>
 <pre><i>pool</i> <b>= Solv::Pool.new</b>
<i>repo</i> <b>=</b> <i>pool</i><b>.add_repo(&quot;my_first_repo&quot;)</b></pre> <p>Attributes can be accessed as usual:</p>
 <pre><i>pool</i><b>.appdata = 42</b>
<b>puts &quot;appdata is #{</b><i>pool</i><b>.appdata}&quot;</b></pre> <p>Iterators also work as expected:</p>
 <pre><b>for</b> <i>solvable</i> <b>in</b> <i>pool</i><b>.solvables_iter() do ...</b></pre> <p>Arrays are passed and returned as array objects:</p>
 <pre><i>jobs</i> <b>= []</b>
<i>problems</i> <b>=</b> <i>solver</i><b>.solve(</b><i>jobs</i><b>)</b></pre> <p>Most classes define a to_s method, so objects can be easily stringified. Many also define an inspect() method.</p>
 <pre><b>puts</b> <i>dep</i>
<b>puts</b> <i>repo</i><b>.inspect</b></pre> <p>Constants live in the namespace of the class they belong to:</p>
 <pre><i>pool</i><b>.set_flag(Solv::Pool::POOL_FLAG_OBSOLETEUSESCOLORS, 1)</b>;</pre> <p>Note that boolean methods have an added trailing “?”, to be consistent with other ruby modules:</p>
 <pre><b>puts &quot;empty&quot; if</b> <i>repo</i><b>.isempty?</b></pre> <h2>TCL SPECIFICS</h2>
<p>Libsolv’s tcl bindings can be loaded with the following statement:</p>
 <pre><b>package require solv</b></pre> <p>Objects are either created by calling class name prefixed with “new_”, or they are returned by calling methods on other objects.</p>
 <pre><b>set pool [solv::new_Pool]</b>
<b>set repo [</b><i>$pool</i> <b>add_repo &quot;my_first_repo&quot;]</b></pre> <p>Swig provides a “cget” method to read object attributes, and a “configure” method to write them:</p>
 <pre><i>$pool</i> <b>configure -appdata 42</b>
<b>puts &quot;appdata is [</b><i>$pool</i> <b>cget -appdata]&quot;</b></pre> <p>The tcl bindings provide a little helper to work with iterators in a foreach style:</p>
 <pre><b>set iter [</b><i>$pool</i> <b>solvables_iter]</b>
<b>solv::iter s</b> <i>$iter</i> <b>{ ... }</b></pre> <p>libsolv’s arrays are mapped to tcl’s lists:</p>
 <pre><b>set jobs [list</b> <i>$job1 $job2</i><b>]</b>
<b>set problems [</b><i>$solver</i> <b>solve</b> <i>$jobs</i><b>]</b>
<b>puts &quot;We have [llength</b> <i>$problems</i><b>] problems...&quot;</b></pre> <p>Stringification is done by calling the object’s “str” method.</p>
 <pre><b>puts [</b><i>$dep</i> <b>str]</b></pre> <p>There is one exception: you have to use “stringify” for Datamatch objects, as swig reports a clash with the “str” attribute.</p>
<p>Some classes also support a “==” method for equality tests, and a “!=” method.</p>
<p>Swig implements all constants as numeric variables, constants belonging to a libsolv class are prefixed with the class name:</p>
 <pre><i>$pool</i> <b>set_flag</b> <i>$solv::Pool_POOL_FLAG_OBSOLETEUSESCOLORS</i> <b>1</b>
<b>puts [</b><i>$solvable</i> <b>lookup_str</b> <i>$solv::SOLVABLE_SUMMARY</i><b>]</b></pre> <h2>LUA SPECIFICS</h2>
<p>Libsolv’s lua bindings can be loaded with the following statement:</p>
 <pre><b>require(&quot;solv&quot;)</b></pre> <p>Objects are either created by calling the constructor method for a class or they are returned by calling methods on other objects.</p>
 <pre><i>pool</i> <b>= solv.Pool()</b>
<i>repo</i> <b>=</b> <i>pool</i><b>:add_repo(&quot;my_first_repo&quot;)</b></pre> <p>Note the “:method” syntax that makes lua add the object as first argument.</p>
<p>Attributes can be accessed as usual:</p>
 <pre><i>pool</i><b>.appdata = 42</b>
<b>print(&quot;appdata is &quot;..pool.appdata)</b></pre> <p>Iterators also work as expected:</p>
 <pre><b>for</b> <i>solvable</i> <b>in</b> <i>pool</i><b>.solvables do ...</b></pre> <p>Note that some functions return a table instead of an iterator, so you need to use “ipairs” for iteration:</p>
 <pre><b>for</b> <i>_</i><b>,solvable</b> <b>in ipairs(</b><i>job</i><b>.solvables()) do ...</b></pre> <p>Arrays are passed and returned as tables:</p>
 <pre><i>jobs</i> <b>= {}</b>
<i>problems</i> <b>=</b> <i>solver</i><b>.solve(</b><i>jobs</i><b>)</b>
<b>if #problems != 0 then ...</b></pre> <p>The bindings define a “__tostring” method for many classes:</p>
 <pre><b>print(</b><i>dep</i><b>)</b>
<b>print((&quot;Package: %</b><i>s</i><b>&quot;):format(</b><i>solvable</i><b>))</b></pre> <p>Constants live in the namespace of the class they belong to:</p>
 <pre><i>pool</i><b>:set_flag(Solv.Pool.POOL_FLAG_OBSOLETEUSESCOLORS, 1)</b>;</pre> <h2>THE SOLV CLASS</h2>
<p>This is the main namespace of the library, you cannot create objects of this type but it contains some useful constants.</p> <h3>CONSTANTS</h3>
<p>Relational flag constants, the first three can be or-ed together</p>
<p><b>REL_LT</b></p>
<p>the “less than” bit</p>
<p><b>REL_EQ</b></p>
<p>the “equals to” bit</p>
<p><b>REL_GT</b></p>
<p>the “greater than” bit</p>
<p><b>REL_ARCH</b></p>
<p>used for relations that describe an extra architecture filter, the version part of the relation is interpreted as architecture.</p>
<p>Special Solvable Ids</p>
<p><b>SOLVID_META</b></p>
<p>Access the meta section of a repository or repodata area. This is like an extra Solvable that has the Id SOLVID_META.</p>
<p><b>SOLVID_POS</b></p>
<p>Use the data position stored inside of the pool instead of accessing some solvable by Id. The bindings have the Datapos objects as an abstraction mechanism, so you most likely do not need this constant.</p>
<p>Constant string Ids</p>
<p><b>ID_NULL</b></p>
<p>Always zero</p>
<p><b>ID_EMPTY</b></p>
<p>Always one, describes the empty string</p>
<p><b>SOLVABLE_NAME</b></p>
<p>The keyname Id of the name of the solvable.</p>
<p><b>...</b></p>
<p>see the libsolv-constantids manpage for a list of fixed Ids.</p> <h2>THE POOL CLASS</h2>
<p>The pool is libsolv’s central resource manager. A pool consists of Solvables, Repositories, Dependencies, each indexed by Ids.</p> <h3>CLASS METHODS</h3> <pre><b>Pool *Pool()</b>
my <i>$pool</i> <b>= solv::Pool-&gt;new()</b>;
<i>pool</i> <b>= solv.Pool()</b>
<i>pool</i> <b>= Solv::Pool.new()</b></pre> <p>Create a new pool instance. In most cases you just need one pool. Note that the returned object &quot;owns&quot; the pool, i.e. if the object is freed, the pool is also freed. You can use the disown method to break this ownership relation.</p> <h3>ATTRIBUTES</h3> <pre><b>void *appdata;</b>                  /* read/write */
<i>$pool</i><b>-&gt;{appdata}</b>
<i>pool</i><b>.appdata</b>
<i>pool</i><b>.appdata</b></pre> <p>Application specific data that may be used in any way by the code using the pool.</p>
 <pre><b>Solvable solvables[];</b>           /* read only */
my <i>$solvable</i> <b>=</b> <i>$pool</i><b>-&gt;{solvables}-&gt;[</b><i>$solvid</i><b>]</b>;
<i>solvable</i> <b>=</b> <i>pool</i><b>.solvables[</b><i>solvid</i><b>]</b>
<i>solvable</i> <b>=</b> <i>pool</i><b>.solvables[</b><i>solvid</i><b>]</b></pre> <p>Look up a Solvable by its id.</p>
 <pre><b>Repo repos[];</b>                   /* read only */
my <i>$repo</i> <b>=</b> <i>$pool</i><b>-&gt;{repos}-&gt;[</b><i>$repoid</i><b>]</b>;
<i>repo</i> <b>=</b> <i>pool</i><b>.repos[</b><i>repoid</i><b>]</b>
<i>repo</i> <b>=</b> <i>pool</i><b>.repos[</b><i>repoid</i><b>]</b></pre> <p>Look up a Repository by its id.</p>
 <pre><b>Repo *installed;</b>                /* read/write */
<i>$pool</i><b>-&gt;{installed} =</b> <i>$repo</i>;
<i>pool</i><b>.installed =</b> <i>repo</i>
<i>pool</i><b>.installed =</b> <i>repo</i></pre> <p>Define which repository contains all the installed packages.</p>
 <pre><b>const char *errstr;</b>             /* read only */
my <i>$err</i> <b>=</b> <i>$pool</i><b>-&gt;{errstr}</b>;
<i>err</i> <b>=</b> <i>pool</i><b>.errstr</b>
<i>err</i> <b>=</b> <i>pool</i><b>.errstr</b></pre> <p>Return the last error string that was stored in the pool.</p> <h3>CONSTANTS</h3>
<p><b>POOL_FLAG_PROMOTEEPOCH</b></p>
<p>Promote the epoch of the providing dependency to the requesting dependency if it does not contain an epoch. Used at some time in old rpm versions, modern systems should never need this.</p>
<p><b>POOL_FLAG_FORBIDSELFCONFLICTS</b></p>
<p>Disallow the installation of packages that conflict with themselves. Debian always allows self-conflicting packages, rpm used to forbid them but switched to also allowing them since rpm-4.9.0.</p>
<p><b>POOL_FLAG_OBSOLETEUSESPROVIDES</b></p>
<p>Make obsolete type dependency match against provides instead of just the name and version of packages. Very old versions of rpm used the name/version, then it got switched to provides and later switched back again to just name/version.</p>
<p><b>POOL_FLAG_IMPLICITOBSOLETEUSESPROVIDES</b></p>
<p>An implicit obsoletes is the internal mechanism to remove the old package on an update. The default is to remove all packages with the same name, rpm-5 switched to also removing packages providing the same name.</p>
<p><b>POOL_FLAG_OBSOLETEUSESCOLORS</b></p>
<p>Rpm’s multilib implementation distinguishes between 32bit and 64bit packages (the terminology is that they have a different color). If obsoleteusescolors is set, packages with different colors will not obsolete each other.</p>
<p><b>POOL_FLAG_IMPLICITOBSOLETEUSESCOLORS</b></p>
<p>Same as POOL_FLAG_OBSOLETEUSESCOLORS, but used to find out if packages of the same name can be installed in parallel. For current Fedora systems, POOL_FLAG_OBSOLETEUSESCOLORS should be false and POOL_FLAG_IMPLICITOBSOLETEUSESCOLORS should be true (this is the default if FEDORA is defined when libsolv is compiled).</p>
<p><b>POOL_FLAG_NOINSTALLEDOBSOLETES</b></p>
<p>Since version 4.9.0 rpm considers the obsoletes of installed packages when checking for dependency conflicts, thus you may not install a package that is obsoleted by some other installed package unless you also erase the other package.</p>
<p><b>POOL_FLAG_HAVEDISTEPOCH</b></p>
<p>Mandriva added a new field called distepoch that gets checked in version comparison if the epoch/version/release of two packages are the same.</p>
<p><b>POOL_FLAG_NOOBSOLETESMULTIVERSION</b></p>
<p>If a package is installed in multiversion mode, rpm used to ignore both the implicit obsoletes and the obsolete dependency of a package. This was changed to ignoring just the implicit obsoletes, thus you may install multiple versions of the same name, but obsoleted packages still get removed.</p>
<p><b>POOL_FLAG_ADDFILEPROVIDESFILTERED</b></p>
<p>Make the addfileprovides method only add files from the standard locations (i.e. the “bin” and “etc” directories). This is useful if you have only few packages that use non-standard file dependencies, but you still want the fast speed that addfileprovides() generates.</p>
<p><b>POOL_FLAG_NOWHATPROVIDESAUX</b></p>
<p>Disable the creation of the auxiliary whatprovides index. This saves a bit of memory but also makes the whatprovides lookups a bit slower.</p>
<p><b>POOL_FLAG_WHATPROVIDESWITHDISABLED</b></p>
<p>Make the whatprovides index also contain disabled packages. This means that you do not need to recreate the index if a package is enabled/disabled, i.e. the pool→considered bitmap is changed.</p> <h3>METHODS</h3> <pre><b>void free()</b>
<i>$pool</i><b>-&gt;free()</b>;
<i>pool</i><b>.free()</b>
<i>pool</i><b>.free()</b></pre> <p>Force a free of the pool. After this call, you must not access any object that still references the pool.</p>
 <pre><b>void disown()</b>
<i>$pool</i><b>-&gt;disown()</b>;
<i>pool</i><b>.disown()</b>
<i>pool</i><b>.disown()</b></pre> <p>Break the ownership relation between the binding object and the pool. After this call, the pool will not get freed even if the object goes out of scope. This also means that you must manually call the free method to free the pool data.</p>
 <pre><b>void setdebuglevel(int</b> <i>level</i><b>)</b>
<i>$pool</i><b>-&gt;setdebuglevel(</b><i>$level</i><b>)</b>;
<i>pool</i><b>.setdebuglevel(</b><i>level</i><b>)</b>
<i>pool</i><b>.setdebuglevel(</b><i>level</i><b>)</b></pre> <p>Set the debug level. A value of zero means no debug output, the higher the value, the more output is generated.</p>
 <pre><b>int set_flag(int</b> <i>flag</i><b>, int</b> <i>value</i><b>)</b>
my <i>$oldvalue</i> <b>=</b> <i>$pool</i><b>-&gt;set_flag(</b><i>$flag</i><b>,</b> <i>$value</i><b>)</b>;
<i>oldvalue</i> <b>=</b> <i>pool</i><b>.set_flag(</b><i>flag</i><b>,</b> <i>value</i><b>)</b>
<i>oldvalue</i> <b>=</b> <i>pool</i><b>.set_flag(</b><i>flag</i><b>,</b> <i>value</i><b>)</b></pre>  <pre><b>int get_flag(int</b> <i>flag</i><b>)</b>
my <i>$value</i> <b>=</b> <i>$pool</i><b>-&gt;get_flag(</b><i>$flag</i><b>)</b>;
<i>value</i> <b>=</b> <i>pool</i><b>.get_flag(</b><i>flag</i><b>)</b>
<i>value</i> <b>=</b> <i>pool</i><b>.get_flag(</b><i>flag</i><b>)</b></pre> <p>Set/get a pool specific flag. The flags define how the system works, e.g. how the package manager treats obsoletes. The default flags should be sane for most applications, but in some cases you may want to tweak a flag, for example if you want to solve package dependencies for some other system.</p>
 <pre><b>void set_rootdir(const char *</b><i>rootdir</i><b>)</b>
<i>$pool</i><b>-&gt;set_rootdir(</b><i>rootdir</i><b>)</b>;
<i>pool</i><b>.set_rootdir(</b><i>rootdir</i><b>)</b>
<i>pool</i><b>.set_rootdir(</b><i>rootdir</i><b>)</b></pre>  <pre><b>const char *get_rootdir()</b>
my <i>$rootdir</i> <b>=</b> <i>$pool</i><b>-&gt;get_rootdir()</b>;
<i>rootdir</i> <b>=</b> <i>pool</i><b>.get_rootdir()</b>
<i>rootdir</i> <b>=</b> <i>pool</i><b>.get_rootdir()</b></pre> <p>Set/get the rootdir to use. This is useful if you want package management to work only in some directory, for example if you want to setup a chroot jail. Note that the rootdir will only be prepended to file paths if the <b>REPO_USE_ROOTDIR</b> flag is used.</p>
 <pre><b>void setarch(const char *</b><i>arch</i> <b>= 0)</b>
<i>$pool</i><b>-&gt;setarch()</b>;
<i>pool</i><b>.setarch()</b>
<i>pool</i><b>.setarch()</b></pre> <p>Set the architecture for your system. The architecture is used to determine which packages are installable. It defaults to the result of “uname -m”.</p>
 <pre><b>Repo add_repo(const char *</b><i>name</i><b>)</b>
<i>$repo</i> <b>=</b> <i>$pool</i><b>-&gt;add_repo(</b><i>$name</i><b>)</b>;
<i>repo</i> <b>=</b> <i>pool</i><b>.add_repo(</b><i>name</i><b>)</b>
<i>repo</i> <b>=</b> <i>pool</i><b>.add_repo(</b><i>name</i><b>)</b></pre> <p>Add a Repository with the specified name to the pool. The repository is empty on creation, use the repository methods to populate it with packages.</p>
 <pre><b>Repoiterator repos_iter()</b>
<b>for my</b> <i>$repo</i> <b>(</b><i>@</i><b>{</b><i>$pool</i><b>-&gt;repos_iter()})</b>
<b>for</b> <i>repo</i> <b>in</b> <i>pool</i><b>.repos_iter():</b>
<b>for</b> <i>repo</i> <b>in</b> <i>pool</i><b>.repos_iter()</b></pre> <p>Iterate over the existing repositories.</p>
 <pre><b>Solvableiterator solvables_iter()</b>
<b>for my</b> <i>$solvable</i> <b>(</b><i>@</i><b>{</b><i>$pool</i><b>-&gt;solvables_iter()})</b>
<b>for</b> <i>solvable</i> <b>in</b> <i>pool</i><b>.solvables_iter():</b>
<b>for</b> <i>solvable</i> <b>in</b> <i>pool</i><b>.solvables_iter()</b></pre> <p>Iterate over the existing solvables.</p>
 <pre><b>Dep Dep(const char *</b><i>str</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$dep</i> <b>=</b> <i>$pool</i><b>-&gt;Dep(</b><i>$string</i><b>)</b>;
<i>dep</i> <b>=</b> <i>pool</i><b>.Dep(</b><i>string</i><b>)</b>
<i>dep</i> <b>=</b> <i>pool</i><b>.Dep(</b><i>string</i><b>)</b></pre> <p>Create an object describing a string or dependency. If the string is currently not in the pool and <i>create</i> is false, <b>undef</b>/<b>None</b>/<b>nil</b> is returned.</p>
 <pre><b>void addfileprovides()</b>
<i>$pool</i><b>-&gt;addfileprovides()</b>;
<i>pool</i><b>.addfileprovides()</b>
<i>pool</i><b>.addfileprovides()</b></pre>  <pre><b>Id *addfileprovides_queue()</b>
my <i>@ids</i> <b>=</b> <i>$pool</i><b>-&gt;addfileprovides_queue()</b>;
<i>ids</i> <b>=</b> <i>pool</i><b>.addfileprovides_queue()</b>
<i>ids</i> <b>=</b> <i>pool</i><b>.addfileprovides_queue()</b></pre> <p>Some package managers like rpm allow dependencies on files contained in other packages. To allow libsolv to deal with those dependencies in an efficient way, you need to call the addfileprovides method after creating and reading all repositories. This method will scan all dependency for file names and then scan all packages for matching files. If a filename has been matched, it will be added to the provides list of the corresponding package. The addfileprovides_queue variant works the same way but returns an array containing all file dependencies. This information can be stored in the meta section of the repositories to speed up the next time the repository is loaded and addfileprovides is called.</p>
 <pre><b>void createwhatprovides()</b>
<i>$pool</i><b>-&gt;createwhatprovides()</b>;
<i>pool</i><b>.createwhatprovides()</b>
<i>pool</i><b>.createwhatprovides()</b></pre> <p>Create the internal “whatprovides” hash over all of the provides of all installable packages. This method must be called before doing any lookups on provides. It’s encouraged to do it right after all repos are set up, usually right after the call to addfileprovides().</p>
 <pre><b>Solvable *whatprovides(DepId</b> <i>dep</i><b>)</b>
my <i>@solvables</i> <b>=</b> <i>$pool</i><b>-&gt;whatprovides(</b><i>$dep</i><b>)</b>;
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatprovides(</b><i>dep</i><b>)</b>
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatprovides(</b><i>dep</i><b>)</b></pre> <p>Return all solvables that provide the specified dependency. You can use either a Dep object or a simple Id as argument.</p>
 <pre><b>Solvable *best_solvables(Solvable *</b><i>solvables</i><b>, int</b> <i>flags</i> <b>= 0)</b>
my <i>@solvables</i> <b>=</b> <i>$pool</i><b>-&gt;best_solvables(</b><i>$solvables</i><b>)</b>;
<i>solvables</i> <b>=</b> <i>pool</i><b>.best_solvables(</b><i>solvables</i><b>)</b>
<i>solvables</i> <b>=</b> <i>pool</i><b>.best_solvables(</b><i>solvables</i><b>)</b></pre> <p>Filter list of solvables by repo priority, architecture and version.</p>
 <pre><b>Solvable *whatcontainsdep(Id</b> <i>keyname</i><b>, DepId</b> <i>dep</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>@solvables</i> <b>=</b> <i>$pool</i><b>-&gt;whatcontainsdep(</b><i>$keyname</i><b>,</b> <i>$dep</i><b>)</b>;
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatcontainsdep(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b>
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatcontainsdep(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b></pre> <p>Return all solvables for which keyname contains the dependency.</p>
 <pre><b>Solvable *whatmatchesdep(Id</b> <i>keyname</i><b>, DepId</b> <i>dep</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>@solvables</i> <b>=</b> <i>$pool</i><b>-&gt;whatmatchesdep(</b><i>$keyname</i><b>,</b> <i>$sdep</i><b>)</b>;
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatmatchesdep(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b>
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatmatchesdep(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b></pre> <p>Return all solvables that have dependencies in keyname that match the dependency.</p>
 <pre><b>Solvable *whatmatchessolvable(Id</b> <i>keyname</i><b>, Solvable</b> <i>solvable</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>@solvables</i> <b>=</b> <i>$pool</i><b>-&gt;whatmatchessolvable(</b><i>$keyname</i><b>,</b> <i>$solvable</i><b>)</b>;
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatmatchessolvable(</b><i>keyname</i><b>,</b> <i>solvable</i><b>)</b>
<i>solvables</i> <b>=</b> <i>pool</i><b>.whatmatchessolvable(</b><i>keyname</i><b>,</b> <i>solvable</i><b>)</b></pre> <p>Return all solvables that match package dependencies against solvable’s provides.</p>
 <pre><b>Id *matchprovidingids(const char *</b><i>match</i><b>, int</b> <i>flags</i><b>)</b>
my <i>@ids</i> <b>=</b> <i>$pool</i><b>-&gt;matchprovidingids(</b><i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>ids</i> <b>=</b> <i>pool</i><b>.matchprovidingids(</b><i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>ids</i> <b>=</b> <i>pool</i><b>.matchprovidingids(</b><i>match</i><b>,</b> <i>flags</i><b>)</b></pre> <p>Search the names of all provides and return the ones matching the specified string. See the Dataiterator class for the allowed flags.</p>
 <pre><b>Id towhatprovides(Id *</b><i>ids</i><b>)</b>
my <i>$offset</i> <b>=</b> <i>$pool</i><b>-&gt;towhatprovides(\</b><i>@ids</i><b>)</b>;
<i>offset</i> <b>=</b> <i>pool</i><b>.towhatprovides(</b><i>ids</i><b>)</b>
<i>offset</i> <b>=</b> <i>pool</i><b>.towhatprovides(</b><i>ids</i><b>)</b></pre> <p>“Internalize” an array containing Ids. The returned value can be used to create solver jobs working on a specific set of packages. See the Solver class for more information.</p>
 <pre><b>void set_namespaceproviders(DepId</b> <i>ns</i><b>, DepId</b> <i>evr</i><b>, bool</b> <i>value</i> <b>= 1)</b>
<i>$pool</i><b>-&gt;set_namespaceproviders(</b><i>$ns</i><b>,</b> <i>$evr</i><b>, 1)</b>;
<i>pool</i><b>.set_namespaceproviders(</b><i>ns</i><b>,</b> <i>evr</i><b>,</b> <i>True</i><b>)</b>
<i>pool</i><b>.set_namespaceproviders(</b><i>ns</i><b>,</b> <i>evr</i><b>,</b> <i>true</i><b>)</b></pre> <p>Manually set a namespace provides entry in the whatprovides index.</p>
 <pre><b>void flush_namespaceproviders(DepId</b> <i>ns</i><b>, DepId</b> <i>evr</i><b>)</b>
<i>$pool</i><b>-&gt;flush_namespaceproviders(</b><i>$ns</i><b>,</b> <i>$evr</i><b>)</b>;
<i>$pool</i><b>.flush_namespaceproviders(</b><i>ns</i><b>,</b> <i>evr</i><b>)</b>
<i>$pool</i><b>.flush_namespaceproviders(</b><i>ns</i><b>,</b> <i>evr</i><b>)</b></pre> <p>Flush the cache of all namespaceprovides matching the specified namespace dependency. You can use zero as a wildcard argument.</p>
 <pre><b>bool isknownarch(DepId</b> <i>id</i><b>)</b>
my <i>$bool</i> <b>=</b> <i>$pool</i><b>-&gt;isknownarch(</b><i>$id</i><b>)</b>;
<i>bool</i> <b>=</b> <i>pool</i><b>.isknownarch(</b><i>id</i><b>)</b>
<i>bool</i> <b>=</b> <i>pool</i><b>.isknownarch?(</b><i>id</i><b>)</b></pre> <p>Return true if the specified Id describes a known architecture.</p>
 <pre><b>Solver Solver()</b>
my <i>$solver</i> <b>=</b> <i>$pool</i><b>-&gt;Solver()</b>;
<i>solver</i> <b>=</b> <i>pool</i><b>.Solver()</b>
<i>solver</i> <b>=</b> <i>pool</i><b>.Solver()</b></pre> <p>Create a new solver object.</p>
 <pre><b>Job Job(int</b> <i>how</i><b>, Id</b> <i>what</i><b>)</b>
my <i>$job</i> <b>=</b> <i>$pool</i><b>-&gt;Job(</b><i>$how</i><b>,</b> <i>$what</i><b>)</b>;
<i>job</i> <b>=</b> <i>pool</i><b>.Job(</b><i>how</i><b>,</b> <i>what</i><b>)</b>
<i>job</i> <b>=</b> <i>pool</i><b>.Job(</b><i>how</i><b>,</b> <i>what</i><b>)</b></pre> <p>Create a new Job object. Kind of low level, in most cases you would instead use a Selection or Dep job constructor.</p>
 <pre><b>Selection Selection()</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;Selection()</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.Selection()</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.Selection()</b></pre> <p>Create an empty selection. Useful as a starting point for merging other selections.</p>
 <pre><b>Selection Selection_all()</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;Selection_all()</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.Selection_all()</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.Selection_all()</b></pre> <p>Create a selection containing all packages. Useful as starting point for intersecting other selections or for update/distupgrade jobs.</p>
 <pre><b>Selection select(const char *</b><i>name</i><b>, int</b> <i>flags</i><b>)</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;select(</b><i>$name</i><b>,</b> <i>$flags</i><b>)</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.select(</b><i>name</i><b>,</b> <i>flags</i><b>)</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.select(</b><i>name</i><b>,</b> <i>flags</i><b>)</b></pre> <p>Create a selection by matching packages against the specified string. See the Selection class for a list of flags and how to create solver jobs from a selection.</p>
 <pre><b>Selection matchdeps(const char *</b><i>name</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;matchdeps(</b><i>$name</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.matchdeps(</b><i>name</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.matchdeps(</b><i>name</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Create a selection by matching package dependencies against the specified string. This can be used if you want to match other dependency types than “provides”.</p>
 <pre><b>Selection matchdepid(DepId</b> <i>dep</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;matchdepid(</b><i>$dep</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.matchdepid(</b><i>dep</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.matchdepid(</b><i>dep</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Create a selection by matching package dependencies against the specified dependency. This may be faster than matchdeps and also works with complex dependencies. The downside is that you cannot use globs or case insensitive matching.</p>
 <pre><b>Selection matchsolvable(Solvable</b> <i>solvable</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>$sel</i> <b>=</b> <i>$pool</i><b>-&gt;matchsolvable(</b><i>$solvable</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i> <b>=</b> <i>pool</i><b>.matchsolvable(</b><i>solvable</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i> <b>=</b> <i>pool</i><b>.matchsolvable(</b><i>solvable</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Create a selection by matching package dependencies against the specified solvable’s provides.</p>
 <pre><b>void setpooljobs(Jobs *</b><i>jobs</i><b>)</b>
<i>$pool</i><b>-&gt;setpooljobs(\</b><i>@jobs</i><b>)</b>;
<i>pool</i><b>.setpooljobs(</b><i>jobs</i><b>)</b>
<i>pool</i><b>.setpooljobs(</b><i>jobs</i><b>)</b></pre>  <pre><b>Job *getpooljobs()</b>
<i>@jobs</i> <b>=</b> <i>$pool</i><b>-&gt;getpooljobs()</b>;
<i>jobs</i> <b>=</b> <i>pool</i><b>.getpooljobs()</b>
<i>jobs</i> <b>=</b> <i>pool</i><b>.getpooljobs()</b></pre> <p>Get/Set fixed jobs stored in the pool. Those jobs are automatically appended to all solver jobs, they are meant for fixed configurations like which packages can be multiversion installed, which packages were userinstalled, or which packages must not be erased.</p>
 <pre><b>void set_loadcallback(Callable *</b><i>callback</i><b>)</b>
<i>$pool</i><b>-&gt;setloadcallback(\</b><i>&amp;callbackfunction</i><b>)</b>;
<i>pool</i><b>.setloadcallback(</b><i>callbackfunction</i><b>)</b>
<i>pool</i><b>.setloadcallback { |</b><i>repodata</i><b>| ... }</b></pre> <p>Set the callback function called when repository metadata needs to be loaded on demand. To make use of this feature, you need to create repodata stubs that tell the library which data is available but not loaded. If later on the data needs to be accessed, the callback function is called with a repodata argument. You can then load the data (maybe fetching it first from a remote server). The callback should return true if the data has been made available.</p>
 <pre>/* bindings only */
<i>$pool</i><b>-&gt;appdata_disown()</b>
<i>pool</i><b>.appdata_disown()</b>
<i>pool</i><b>.appdata_disown()</b></pre> <p>Decrement the reference count of the appdata object. This can be used to break circular references (e.g. if the pool’s appdata value points to some meta data structure that contains a pool handle). If used incorrectly, this method can lead to application crashes, so beware. (This method is a no-op for ruby and tcl.)</p>
 <pre><b>Id *get_considered_list()</b>
my <i>@ids</i> <b>=</b> <i>$pool</i><b>-&gt;get_considered_list()</b>;
<i>ids</i> <b>=</b> <i>pool</i><b>.get_considered_list()</b>
<i>ids</i> <b>=</b> <i>pool</i><b>.get_considered_list()</b></pre>  <pre><b>void set_considered_list(Id *</b><i>ids</i><b>)</b>
<i>$pool</i><b>-&gt;set_considered_list(\</b><i>@ids</i><b>)</b>;
<i>pool</i><b>.set_considered_list(</b><i>ids</i><b>)</b>
<i>pool</i><b>.set_considered_list(</b><i>ids</i><b>)</b></pre> <p>Get/set the list of solvables that are eligible for installation. Note that you need to recreate the whatprovides hash after changing the list.</p>
 <pre><b>Id *get_disabled_list()</b>
my <i>@ids</i> <b>=</b> <i>$pool</i><b>-&gt;get_disabled_list()</b>;
<i>ids</i> <b>=</b> <i>pool</i><b>.get_disabled_list()</b>
<i>ids</i> <b>=</b> <i>pool</i><b>.get_disabled_list()</b></pre>  <pre><b>void set_disabled_list(Id *</b><i>ids</i><b>)</b>
<i>$pool</i><b>-&gt;set_disabled_list(\</b><i>@ids</i><b>)</b>;
<i>pool</i><b>.set_disabled_list(</b><i>ids</i><b>)</b>
<i>pool</i><b>.set_disabled_list(</b><i>ids</i><b>)</b></pre> <p>Get/set the list of solvables that are not eligible for installation. This is basically the inverse of the “considered” methods above, i.e. calling “set_disabled_list()” with an empty list will make all solvables eligible for installation. Note you need to recreate the whatprovides hash after changing the list.</p>
 <pre><b>const char *solvableset2str(Solvable *</b><i>solvables</i><b>)</b>
my <i>$str</i> <b>=</b> <i>$pool</i><b>-&gt;solvableset2str(</b><i>$solvables</i><b>)</b>;
<i>str</i> <b>=</b> <i>pool</i><b>.solvableset2str(</b><i>solvables</i><b>)</b>
<i>str</i> <b>=</b> <i>pool</i><b>.solvableset2str(</b><i>solvables</i><b>)</b></pre> <p>Return a string describing a list of solvables. The method tries to reduce the output by using version ranges if possible.</p> <h3>DATA RETRIEVAL METHODS</h3>
<p>In the following functions, the <i>keyname</i> argument describes what to retrieve. For the standard cases you can use the available Id constants. For example,</p>
 <pre><b>$solv::SOLVABLE_SUMMARY</b>
<b>solv.SOLVABLE_SUMMARY</b>
<b>Solv::SOLVABLE_SUMMARY</b></pre> <p>selects the “Summary” entry of a solvable. The <i>solvid</i> argument selects the desired solvable by Id.</p>
 <pre><b>const char *lookup_str(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$string</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_str(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>string</i> <b>=</b> <i>pool</i><b>.lookup_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>string</i> <b>=</b> <i>pool</i><b>.lookup_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>Id lookup_id(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$id</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_id(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>id</i> <b>=</b> <i>pool</i><b>.lookup_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>id</i> <b>=</b> <i>pool</i><b>.lookup_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>unsigned long long lookup_num(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, unsigned long long</b> <i>notfound</i> <b>= 0)</b>
my <i>$num</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_num(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>num</i> <b>=</b> <i>pool</i><b>.lookup_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>num</i> <b>=</b> <i>pool</i><b>.lookup_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>bool lookup_void(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$bool</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_void(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>bool</i> <b>=</b> <i>pool</i><b>.lookup_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>bool</i> <b>=</b> <i>pool</i><b>.lookup_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>Id *lookup_idarray(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>@ids</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_idarray(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>ids</i> <b>=</b> <i>pool</i><b>.lookup_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>ids</i> <b>=</b> <i>pool</i><b>.lookup_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>Chksum lookup_checksum(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$chksum</i> <b>=</b> <i>$pool</i><b>-&gt;lookup_checksum(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>chksum</i> <b>=</b> <i>pool</i><b>.lookup_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>chksum</i> <b>=</b> <i>pool</i><b>.lookup_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Lookup functions. Return the data element stored in the specified solvable. You should probably use the methods of the Solvable class instead.</p>
 <pre><b>Dataiterator Dataiterator(Id</b> <i>keyname</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$pool</i><b>-&gt;Dataiterator(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>pool</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>pool</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>Dataiterator Dataiterator_solvid(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$pool</i><b>-&gt;Dataiterator(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>pool</i><b>.Dataiterator(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>pool</i><b>.Dataiterator(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>for my</b> <i>$d</i> <b>(</b><i>@$di</i><b>)</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i><b>:</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i></pre> <p>Iterate over the matching data elements. See the Dataiterator class for more information. The Dataiterator method iterates over all solvables in the pool, whereas the Dataiterator_solvid only iterates over the specified solvable.</p> <h3>ID METHODS</h3>
<p>The following methods deal with Ids, i.e. integers representing objects in the pool. They are considered “low level”, in most cases you would not use them but instead the object orientated methods.</p>
 <pre><b>Repo id2repo(Id</b> <i>id</i><b>)</b>
<i>$repo</i> <b>=</b> <i>$pool</i><b>-&gt;id2repo(</b><i>$id</i><b>)</b>;
<i>repo</i> <b>=</b> <i>pool</i><b>.id2repo(</b><i>id</i><b>)</b>
<i>repo</i> <b>=</b> <i>pool</i><b>.id2repo(</b><i>id</i><b>)</b></pre> <p>Lookup an existing Repository by id. You can also do this by using the <b>repos</b> attribute.</p>
 <pre><b>Solvable id2solvable(Id</b> <i>id</i><b>)</b>
<i>$solvable</i> <b>=</b> <i>$pool</i><b>-&gt;id2solvable(</b><i>$id</i><b>)</b>;
<i>solvable</i> <b>=</b> <i>pool</i><b>.id2solvable(</b><i>id</i><b>)</b>
<i>solvable</i> <b>=</b> <i>pool</i><b>.id2solvable(</b><i>id</i><b>)</b></pre> <p>Lookup an existing Repository by id. You can also do this by using the <b>solvables</b> attribute.</p>
 <pre><b>const char *solvid2str(Id</b> <i>id</i><b>)</b>
my <i>$str</i> <b>=</b> <i>$pool</i><b>-&gt;solvid2str(</b><i>$id</i><b>)</b>;
<i>str</i> <b>=</b> <i>pool</i><b>.solvid2str(</b><i>id</i><b>)</b>
<i>str</i> <b>=</b> <i>pool</i><b>.solvid2str(</b><i>id</i><b>)</b></pre> <p>Return a string describing the Solvable with the specified id. The string consists of the name, version, and architecture of the Solvable.</p>
 <pre><b>const char *solvidset2str(Id *</b><i>solvids</i><b>)</b>
my <i>$str</i> <b>=</b> <i>$pool</i><b>-&gt;solvidset2str(\</b><i>@solvids</i><b>)</b>;
<i>str</i> <b>=</b> <i>pool</i><b>.solvidset2str(</b><i>solvids</i><b>)</b>
<i>str</i> <b>=</b> <i>pool</i><b>.solvidset2str(</b><i>solvids</i><b>)</b></pre> <p>Return a string describing a list of solvables. The method tries to reduce the output by using version ranges if possible.</p>
 <pre><b>Id str2id(const char *</b><i>str</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$id</i> <b>=</b> <i>pool</i><b>-&gt;str2id(</b><i>$string</i><b>)</b>;
<i>id</i> <b>=</b> <i>pool</i><b>.str2id(</b><i>string</i><b>)</b>
<i>id</i> <b>=</b> <i>pool</i><b>.str2id(</b><i>string</i><b>)</b></pre>  <pre><b>const char *id2str(Id</b> <i>id</i><b>)</b>
<i>$string</i> <b>=</b> <i>pool</i><b>-&gt;id2str(</b><i>$id</i><b>)</b>;
<i>string</i> <b>=</b> <i>pool</i><b>.id2str(</b><i>id</i><b>)</b>
<i>string</i> <b>=</b> <i>pool</i><b>.id2str(</b><i>id</i><b>)</b></pre> <p>Convert a string into an Id and back. If the string is currently not in the pool and <i>create</i> is false, zero is returned.</p>
 <pre><b>Id rel2id(Id</b> <i>name</i><b>, Id</b> <i>evr</i><b>, int</b> <i>flags</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$id</i> <b>=</b> <i>pool</i><b>-&gt;rel2id(</b><i>$nameid</i><b>,</b> <i>$evrid</i><b>,</b> <i>$flags</i><b>)</b>;
<i>id</i> <b>=</b> <i>pool</i><b>.rel2id(</b><i>nameid</i><b>,</b> <i>evrid</i><b>,</b> <i>flags</i><b>)</b>
<i>id</i> <b>=</b> <i>pool</i><b>.rel2id(</b><i>nameid</i><b>,</b> <i>evrid</i><b>,</b> <i>flags</i><b>)</b></pre> <p>Create a “relational” dependency. Such dependencies consist of a name part, <i>flags</i> describing the relation, and a version part. The flags are:</p>
 <pre><b>$solv::REL_EQ | $solv::REL_GT | $solv::REL_LT</b>
<b>solv.REL_EQ | solv.REL_GT | solv.REL_LT</b>
<b>Solv::REL_EQ | Solv::REL_GT | Solv::REL_LT</b></pre> <p>Thus, if you want a “&lt;=” relation, you would use <b>REL_LT | REL_EQ</b>.</p>
 <pre><b>Id id2langid(Id</b> <i>id</i><b>, const char *</b><i>lang</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$id</i> <b>=</b> <i>$pool</i><b>-&gt;id2langid(</b><i>$id</i><b>,</b> <i>$language</i><b>)</b>;
<i>id</i> <b>=</b> <i>pool</i><b>.id2langid(</b><i>id</i><b>,</b> <i>language</i><b>)</b>
<i>id</i> <b>=</b> <i>pool</i><b>.id2langid(</b><i>id</i><b>,</b> <i>language</i><b>)</b></pre> <p>Create a language specific Id from some other id. This function simply converts the id into a string, appends a dot and the specified language to the string and converts the result back into an Id.</p>
 <pre><b>const char *dep2str(Id</b> <i>id</i><b>)</b>
<i>$string</i> <b>=</b> <i>pool</i><b>-&gt;dep2str(</b><i>$id</i><b>)</b>;
<i>string</i> <b>=</b> <i>pool</i><b>.dep2str(</b><i>id</i><b>)</b>
<i>string</i> <b>=</b> <i>pool</i><b>.dep2str(</b><i>id</i><b>)</b></pre> <p>Convert a dependency id into a string. If the id is just a string, this function has the same effect as id2str(). For relational dependencies, the result is the correct “name relation evr” string.</p> <h2>THE DEPENDENCY CLASS</h2>
<p>The dependency class is an object orientated way to work with strings and dependencies. Internally, dependencies are represented as Ids, i.e. simple numbers. Dependency objects can be constructed by using the Pool’s Dep() method.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>             /* read only */
<i>$dep</i><b>-&gt;{pool}</b>
<i>dep</i><b>.pool</b>
<i>dep</i><b>.pool</b></pre> <p>Back reference to the pool this dependency belongs to.</p>
 <pre><b>Id id;</b>          /* read only */
<i>$dep</i><b>-&gt;{id}</b>
<i>dep</i><b>.id</b>
<i>dep</i><b>.id</b></pre> <p>The id of this dependency.</p> <h3>METHODS</h3> <pre><b>Dep Rel(int</b> <i>flags</i><b>, DepId</b> <i>evrid</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$reldep</i> <b>=</b> <i>$dep</i><b>-&gt;Rel(</b><i>$flags</i><b>,</b> <i>$evrdep</i><b>)</b>;
<i>reldep</i> <b>=</b> <i>dep</i><b>.Rel(</b><i>flags</i><b>,</b> <i>evrdep</i><b>)</b>
<i>reldep</i> <b>=</b> <i>dep</i><b>.Rel(</b><i>flags</i><b>,</b> <i>evrdep</i><b>)</b></pre> <p>Create a relational dependency from the caller dependency, the flags, and a dependency describing the “version” part. See the pool’s rel2id method for a description of the flags.</p>
 <pre><b>Selection Selection_name(int</b> <i>setflags</i> <b>= 0)</b>
my <i>$sel</i> <b>=</b> <i>$dep</i><b>-&gt;Selection_name()</b>;
<i>sel</i> <b>=</b> <i>dep</i><b>.Selection_name()</b>
<i>sel</i> <b>=</b> <i>dep</i><b>.Selection_name()</b></pre> <p>Create a Selection from a dependency. The selection consists of all packages that have a name equal to the dependency. If the dependency is of a relational type, the packages version must also fulfill the dependency.</p>
 <pre><b>Selection Selection_provides(int</b> <i>setflags</i> <b>= 0)</b>
my <i>$sel</i> <b>=</b> <i>$dep</i><b>-&gt;Selection_provides()</b>;
<i>sel</i> <b>=</b> <i>dep</i><b>.Selection_provides()</b>
<i>sel</i> <b>=</b> <i>dep</i><b>.Selection_provides()</b></pre> <p>Create a Selection from a dependency. The selection consists of all packages that have at least one provides matching the dependency.</p>
 <pre><b>const char *str()</b>
my <i>$str</i> <b>=</b> <i>$dep</i><b>-&gt;str()</b>;
<i>str</i> <b>=</b> <i>$dep</i><b>.str()</b>
<i>str</i> <b>=</b> <i>$dep</i><b>.str()</b></pre> <p>Return a string describing the dependency.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$dep</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>dep</i><b>)</b>
<i>str</i> <b>=</b> <i>dep</i><b>.to_s</b></pre> <p>Same as calling the str() method.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$dep1</i> <b>==</b> <i>$dep2</i><b>)</b>
<b>if</b> <i>dep1</i> <b>==</b> <i>dep2</i><b>:</b>
<b>if</b> <i>dep1</i> <b>==</b> <i>dep2</i></pre> <p>Two dependencies are equal if they are part of the same pool and have the same ids.</p> <h2>THE REPOSITORY CLASS</h2>
<p>A Repository describes a group of packages, normally coming from the same source. Repositories are created by the Pool’s add_repo() method.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                     /* read only */
<i>$repo</i><b>-&gt;{pool}</b>
<i>repo</i><b>.pool</b>
<i>repo</i><b>.pool</b></pre> <p>Back reference to the pool this dependency belongs to.</p>
 <pre><b>Id id;</b>                          /* read only */
<i>$repo</i><b>-&gt;{id}</b>
<i>repo</i><b>.id</b>
<i>repo</i><b>.id</b></pre> <p>The id of the repository.</p>
 <pre><b>const char *name;</b>               /* read/write */
<i>$repo</i><b>-&gt;{name}</b>
<i>repo</i><b>.name</b>
<i>repo</i><b>.name</b></pre> <p>The repositories name. To libsolv, the name is just a string with no specific meaning.</p>
 <pre><b>int priority;</b>                   /* read/write */
<i>$repo</i><b>-&gt;{priority}</b>
<i>repo</i><b>.priority</b>
<i>repo</i><b>.priority</b></pre> <p>The priority of the repository. A higher number means that packages of this repository will be chosen over other repositories, even if they have a greater package version.</p>
 <pre><b>int subpriority;</b>                /* read/write */
<i>$repo</i><b>-&gt;{subpriority}</b>
<i>repo</i><b>.subpriority</b>
<i>repo</i><b>.subpriority</b></pre> <p>The sub-priority of the repository. This value is compared when the priorities of two repositories are the same. It is useful to make the library prefer on-disk repositories to remote ones.</p>
 <pre><b>int nsolvables;</b>                 /* read only */
<i>$repo</i><b>-&gt;{nsolvables}</b>
<i>repo</i><b>.nsolvables</b>
<i>repo</i><b>.nsolvables</b></pre> <p>The number of solvables in this repository.</p>
 <pre><b>void *appdata;</b>                  /* read/write */
<i>$repo</i><b>-&gt;{appdata}</b>
<i>repo</i><b>.appdata</b>
<i>repo</i><b>.appdata</b></pre> <p>Application specific data that may be used in any way by the code using the repository.</p>
 <pre><b>Datapos *meta;</b>                  /* read only */
<i>$repo</i><b>-&gt;{meta}</b>
<i>repo</i><b>.meta</b>
<i>repo</i><b>.meta</b></pre> <p>Return a Datapos object of the repodata’s metadata. You can use the lookup methods of the Datapos class to lookup metadata attributes, like the repository timestamp.</p> <h3>CONSTANTS</h3>
<p><b>REPO_REUSE_REPODATA</b></p>
<p>Reuse the last repository data area (“repodata”) instead of creating a new area.</p>
<p><b>REPO_NO_INTERNALIZE</b></p>
<p>Do not internalize the added repository data. This is useful if you plan to add more data because internalization is a costly operation.</p>
<p><b>REPO_LOCALPOOL</b></p>
<p>Use the repodata’s pool for Id storage instead of the global pool. Useful if you don’t want to pollute the global pool with many unneeded ids, like when storing the filelist.</p>
<p><b>REPO_USE_LOADING</b></p>
<p>Use the repodata that is currently being loaded instead of creating a new one. This only makes sense if used in a load callback.</p>
<p><b>REPO_EXTEND_SOLVABLES</b></p>
<p>Do not create new solvables for the new data, but match existing solvables and add the data to them. Repository metadata is often split into multiple parts, with one primary file describing all packages and other parts holding information that is normally not needed, like the changelog.</p>
<p><b>REPO_USE_ROOTDIR</b></p>
<p>Prepend the pool’s rootdir to the path when doing file operations.</p>
<p><b>REPO_NO_LOCATION</b></p>
<p>Do not add a location element to the solvables. Useful if the solvables are not in the final position, so you can add the correct location later in your code.</p>
<p><b>SOLV_ADD_NO_STUBS</b></p>
<p>Do not create stubs for repository parts that can be downloaded on demand.</p>
<p><b>SUSETAGS_RECORD_SHARES</b></p>
<p>This is specific to the add_susetags() method. Susetags allows one to refer to already read packages to save disk space. If this data sharing needs to work over multiple calls to add_susetags, you need to specify this flag so that the share information is made available to subsequent calls.</p> <h3>METHODS</h3> <pre><b>void free(bool</b> <i>reuseids</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;free()</b>;
<i>repo</i><b>.free()</b>
<i>repo</i><b>.free()</b></pre> <p>Free the repository and all solvables it contains. If <i>reuseids</i> is set to true, the solvable ids and the repository id may be reused by the library when added new solvables. Thus you should leave it false if you are not sure that somebody holds a reference.</p>
 <pre><b>void empty(bool</b> <i>reuseids</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;empty()</b>;
<i>repo</i><b>.empty()</b>
<i>repo</i><b>.empty()</b></pre> <p>Free all the solvables in a repository. The repository will be empty after this call. See the free() method for the meaning of <i>reuseids</i>.</p>
 <pre><b>bool isempty()</b>
<i>$repo</i><b>-&gt;isempty()</b>
<i>repo</i><b>.empty()</b>
<i>repo</i><b>.empty?</b></pre> <p>Return true if there are no solvables in this repository.</p>
 <pre><b>void internalize()</b>
<i>$repo</i><b>-&gt;internalize()</b>;
<i>repo</i><b>.internalize()</b>
<i>repo</i><b>.internalize()</b></pre> <p>Internalize added data. Data must be internalized before it is available to the lookup and data iterator functions.</p>
 <pre><b>bool write(FILE *</b><i>fp</i><b>)</b>
<i>$repo</i><b>-&gt;write(</b><i>$fp</i><b>)</b>
<i>repo</i><b>.write(</b><i>fp</i><b>)</b>
<i>repo</i><b>.write(</b><i>fp</i><b>)</b></pre> <p>Write a repo as a “solv” file. These files can be read very fast and thus are a good way to cache repository data. Returns false if there was some error writing the file.</p>
 <pre><b>Solvableiterator solvables_iter()</b>
<b>for my</b> <i>$solvable</i> <b>(</b><i>@</i><b>{</b><i>$repo</i><b>-&gt;solvables_iter()})</b>
<b>for</b> <i>solvable</i> <b>in</b> <i>repo</i><b>.solvables_iter():</b>
<b>for</b> <i>solvable</i> <b>in</b> <i>repo</i><b>.solvables_iter()</b></pre> <p>Iterate over all solvables in a repository.</p>
 <pre><b>Repodata add_repodata(int</b> <i>flags</i> <b>= 0)</b>
my <i>$repodata</i> <b>=</b> <i>$repo</i><b>-&gt;add_repodata()</b>;
<i>repodata</i> <b>=</b> <i>repo</i><b>.add_repodata()</b>
<i>repodata</i> <b>=</b> <i>repo</i><b>.add_repodata()</b></pre> <p>Add a new repodata area to the repository. This is normally automatically done by the repo_add methods, so you need this method only in very rare circumstances.</p>
 <pre><b>void create_stubs()</b>
<i>$repo</i><b>-&gt;create_stubs()</b>;
<i>repo</i><b>.create_stubs()</b>
<i>repo</i><b>.create_stubs()</b></pre> <p>Calls the create_stubs() repodata method for the last repodata of the repository.</p>
 <pre><b>bool iscontiguous()</b>
<i>$repo</i><b>-&gt;iscontiguous()</b>
<i>repo</i><b>.iscontiguous()</b>
<i>repo</i><b>.iscontiguous?</b></pre> <p>Return true if the solvables of this repository are all in a single block with no holes, i.e. they have consecutive ids.</p>
 <pre><b>Repodata first_repodata()</b>
my <i>$repodata</i> <b>=</b> <i>$repo</i><b>-&gt;first_repodata()</b>;
<i>repodata</i> <b>=</b> <i>repo</i><b>.first_repodata()</b>
<i>repodata</i> <b>=</b> <i>repo</i><b>.first_repodata()</b></pre> <p>Checks if all repodatas but the first repodata are extensions, and return the first repodata if this is the case. Useful if you want to do a store/retrieve sequence on the repository to reduce the memory using and enable paging, as this does not work if the repository contains multiple non-extension repodata areas.</p>
 <pre><b>Selection Selection(int</b> <i>setflags</i> <b>= 0)</b>
my <i>$sel</i> <b>=</b> <i>$repo</i><b>-&gt;Selection()</b>;
<i>sel</i> <b>=</b> <i>repo</i><b>.Selection()</b>
<i>sel</i> <b>=</b> <i>repo</i><b>.Selection()</b></pre> <p>Create a Selection consisting of all packages in the repository.</p>
 <pre><b>Dataiterator Dataiterator(Id</b> <i>key</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$repo</i><b>-&gt;Dataiterator(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>repo</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>repo</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>Dataiterator Dataiterator_meta(Id</b> <i>key</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$repo</i><b>-&gt;Dataiterator_meta(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>repo</i><b>.Dataiterator_meta(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>repo</i><b>.Dataiterator_meta(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>for my</b> <i>$d</i> <b>(</b><i>@$di</i><b>)</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i><b>:</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i></pre> <p>Iterate over the matching data elements in this repository. See the Dataiterator class for more information. The Dataiterator() method iterates over all solvables in a repository, whereas the Dataiterator_meta method only iterates over the repository’s meta data.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$repo</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>repo</i><b>)</b>
<i>str</i> <b>=</b> <i>repo</i><b>.to_s</b></pre> <p>Return the name of the repository, or &quot;Repo#&lt;id&gt;&quot; if no name is set.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$repo1</i> <b>==</b> <i>$repo2</i><b>)</b>
<b>if</b> <i>repo1</i> <b>==</b> <i>repo2</i><b>:</b>
<b>if</b> <i>repo1</i> <b>==</b> <i>repo2</i></pre> <p>Two repositories are equal if they belong to the same pool and have the same id.</p> <h3>DATA ADD METHODS</h3> <pre><b>Solvable add_solvable()</b>
<i>$repo</i><b>-&gt;add_solvable()</b>;
<i>repo</i><b>.add_solvable()</b>
<i>repo</i><b>.add_solvable()</b></pre> <p>Add a single empty solvable to the repository. Returns a Solvable object, see the Solvable class for more information.</p>
 <pre><b>bool add_solv(const char *</b><i>name</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_solv(</b><i>$name</i><b>)</b>;
<i>repo</i><b>.add_solv(</b><i>name</i><b>)</b>
<i>repo</i><b>.add_solv(</b><i>name</i><b>)</b></pre>  <pre><b>bool add_solv(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_solv(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_solv(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_solv(</b><i>fp</i><b>)</b></pre> <p>Read a “solv” file and add its contents to the repository. These files can be written with the write() method and are normally used as fast cache for repository metadata.</p>
 <pre><b>bool add_rpmdb(int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_rpmdb()</b>;
<i>repo</i><b>.add_rpmdb()</b>
<i>repo</i><b>.add_rpmdb()</b></pre>  <pre><b>bool add_rpmdb_reffp(FILE *</b><i>reffp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_rpmdb_reffp(</b><i>$reffp</i><b>)</b>;
<i>repo</i><b>.add_rpmdb_reffp(</b><i>reffp</i><b>)</b>
<i>repo</i><b>.add_rpmdb_reffp(</b><i>reffp</i><b>)</b></pre> <p>Add the contents of the rpm database to the repository. If a solv file containing an old version of the database is available, it can be passed as reffp to speed up reading.</p>
 <pre><b>Solvable add_rpm(const char *</b><i>filename</i><b>, int</b> <i>flags</i> <b>= 0)</b>
my <i>$solvable</i> <b>=</b> <i>$repo</i><b>-&gt;add_rpm(</b><i>$filename</i><b>)</b>;
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_rpm(</b><i>filename</i><b>)</b>
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_rpm(</b><i>filename</i><b>)</b></pre> <p>Add the metadata of a single rpm package to the repository.</p>
 <pre><b>bool add_rpmdb_pubkeys(int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_rpmdb_pubkeys()</b>;
<i>repo</i><b>.add_rpmdb_pubkeys()</b>
<i>repo</i><b>.add_rpmdb_pubkeys()</b></pre> <p>Add all pubkeys contained in the rpm database to the repository. Note that newer rpm versions also allow storing the pubkeys in some directory instead of the rpm database.</p>
 <pre><b>Solvable add_pubkey(const char *</b><i>keyfile</i><b>, int</b> <i>flags</i> <b>= 0)</b>
my <i>$solvable</i> <b>=</b> <i>$repo</i><b>-&gt;add_pubkey(</b><i>$keyfile</i><b>)</b>;
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_pubkey(</b><i>keyfile</i><b>)</b>
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_pubkey(</b><i>keyfile</i><b>)</b></pre> <p>Add a pubkey from a file to the repository.</p>
 <pre><b>bool add_rpmmd(FILE *</b><i>fp</i><b>, const char *</b><i>language</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_rpmmd(</b><i>$fp</i><b>,</b> <i>undef</i><b>)</b>;
<i>repo</i><b>.add_rpmmd(</b><i>fp</i><b>,</b> <i>None</i><b>)</b>
<i>repo</i><b>.add_rpmmd(</b><i>fp</i><b>,</b> <i>nil</i><b>)</b></pre> <p>Add metadata stored in the &quot;rpm-md&quot; format (i.e. from files in the “repodata” directory) to a repository. Supported files are &quot;primary&quot;, &quot;filelists&quot;, &quot;other&quot;, &quot;suseinfo&quot;. Do not forget to specify the <b>REPO_EXTEND_SOLVABLES</b> for extension files like &quot;filelists&quot; and &quot;other&quot;. Use the <i>language</i> parameter if you have language extension files, otherwise simply use a <b>undef</b>/<b>None</b>/<b>nil</b> parameter.</p>
 <pre><b>bool add_repomdxml(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_repomdxml(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_repomdxml(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_repomdxml(</b><i>fp</i><b>)</b></pre> <p>Add the repomd.xml meta description from the &quot;rpm-md&quot; format to the repository. This file contains information about the repository like keywords, and also a list of all database files with checksums. The data is added to the &quot;meta&quot; section of the repository, i.e. no package gets created.</p>
 <pre><b>bool add_updateinfoxml(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_updateinfoxml(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_updateinfoxml(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_updateinfoxml(</b><i>fp</i><b>)</b></pre> <p>Add the updateinfo.xml file containing available maintenance updates to the repository. All updates are created as special packages that have a &quot;patch:&quot; prefix in their name.</p>
 <pre><b>bool add_deltainfoxml(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_deltainfoxml(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_deltainfoxml(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_deltainfoxml(</b><i>fp</i><b>)</b></pre> <p>Add the deltainfo.xml file (also called prestodelta.xml) containing available delta-rpms to the repository. The data is added to the &quot;meta&quot; section, i.e. no package gets created.</p>
 <pre><b>bool add_debdb(int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_debdb()</b>;
<i>repo</i><b>.add_debdb()</b>
<i>repo</i><b>.add_debdb()</b></pre> <p>Add the contents of the debian installed package database to the repository.</p>
 <pre><b>bool add_debpackages(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_debpackages(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_debpackages(</b><i>$fp</i><b>)</b>
<i>repo</i><b>.add_debpackages(</b><i>$fp</i><b>)</b></pre> <p>Add the contents of the debian repository metadata (the &quot;packages&quot; file) to the repository.</p>
 <pre><b>Solvable add_deb(const char *</b><i>filename</i><b>, int</b> <i>flags</i> <b>= 0)</b>
my <i>$solvable</i> <b>=</b> <i>$repo</i><b>-&gt;add_deb(</b><i>$filename</i><b>)</b>;
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_deb(</b><i>filename</i><b>)</b>
<i>solvable</i> <b>=</b> <i>repo</i><b>.add_deb(</b><i>filename</i><b>)</b></pre> <p>Add the metadata of a single deb package to the repository.</p>
 <pre><b>bool add_mdk(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_mdk(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_mdk(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_mdk(</b><i>fp</i><b>)</b></pre> <p>Add the contents of the mageia/mandriva repository metadata (the &quot;synthesis.hdlist&quot; file) to the repository.</p>
 <pre><b>bool add_mdk_info(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_mdk_info(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_mdk_info(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_mdk_info(</b><i>fp</i><b>)</b></pre> <p>Extend the packages from the synthesis file with the info.xml and files.xml data. Do not forget to specify <b>REPO_EXTEND_SOLVABLES</b>.</p>
 <pre><b>bool add_arch_repo(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_arch_repo(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_arch_repo(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_arch_repo(</b><i>fp</i><b>)</b></pre> <p>Add the contents of the archlinux repository metadata (the &quot;.db.tar&quot; file) to the repository.</p>
 <pre><b>bool add_arch_local(const char *</b><i>dir</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_arch_local(</b><i>$dir</i><b>)</b>;
<i>repo</i><b>.add_arch_local(</b><i>dir</i><b>)</b>
<i>repo</i><b>.add_arch_local(</b><i>dir</i><b>)</b></pre> <p>Add the contents of the archlinux installed package database to the repository. The <i>dir</i> parameter is usually set to &quot;/var/lib/pacman/local&quot;.</p>
 <pre><b>bool add_content(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_content(</b><i>$fp</i><b>)</b>;
<i>repo</i><b>.add_content(</b><i>fp</i><b>)</b>
<i>repo</i><b>.add_content(</b><i>fp</i><b>)</b></pre> <p>Add the “content” meta description from the susetags format to the repository. This file contains information about the repository like keywords, and also a list of all database files with checksums. The data is added to the &quot;meta&quot; section of the repository, i.e. no package gets created.</p>
 <pre><b>bool add_susetags(FILE *</b><i>fp</i><b>, Id</b> <i>defvendor</i><b>, const char *</b><i>language</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_susetags(</b><i>$fp</i><b>,</b> <i>$defvendor</i><b>,</b> <i>$language</i><b>)</b>;
<i>repo</i><b>.add_susetags(</b><i>fp</i><b>,</b> <i>defvendor</i><b>,</b> <i>language</i><b>)</b>
<i>repo</i><b>.add_susetags(</b><i>fp</i><b>,</b> <i>defvendor</i><b>,</b> <i>language</i><b>)</b></pre> <p>Add repository metadata in the susetags format to the repository. Like with add_rpmmd, you can specify a language if you have language extension files. The <i>defvendor</i> parameter provides a default vendor for packages with missing vendors, it is usually provided in the content file.</p>
 <pre><b>bool add_products(const char *</b><i>dir</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$repo</i><b>-&gt;add_products(</b><i>$dir</i><b>)</b>;
<i>repo</i><b>.add_products(</b><i>dir</i><b>)</b>
<i>repo</i><b>.add_products(</b><i>dir</i><b>)</b></pre> <p>Add the installed SUSE products database to the repository. The <i>dir</i> parameter is usually &quot;/etc/products.d&quot;.</p> <h2>THE SOLVABLE CLASS</h2>
<p>A solvable describes all the information of one package. Each solvable belongs to one repository, it can be added and filled manually but in most cases solvables will get created by the repo_add methods.</p> <h3>ATTRIBUTES</h3> <pre><b>Repo *repo;</b>                     /* read only */
<i>$solvable</i><b>-&gt;{repo}</b>
<i>solvable</i><b>.repo</b>
<i>solvable</i><b>.repo</b></pre> <p>The repository this solvable belongs to.</p>
 <pre><b>Pool *pool;</b>                     /* read only */
<i>$solvable</i><b>-&gt;{pool}</b>
<i>solvable</i><b>.pool</b>
<i>solvable</i><b>.pool</b></pre> <p>The pool this solvable belongs to, same as the pool of the repo.</p>
 <pre><b>Id id;</b>                          /* read only */
<i>$solvable</i><b>-&gt;{id}</b>
<i>solvable</i><b>.id</b>
<i>solvable</i><b>.id</b></pre> <p>The specific id of the solvable.</p>
 <pre><b>char *name;</b>                     /* read/write */
<i>$solvable</i><b>-&gt;{name}</b>
<i>solvable</i><b>.name</b>
<i>solvable</i><b>.name</b></pre>  <pre><b>char *evr;</b>                      /* read/write */
<i>$solvable</i><b>-&gt;{evr}</b>
<i>solvable</i><b>.evr</b>
<i>solvable</i><b>.evr</b></pre>  <pre><b>char *arch;</b>                     /* read/write */
<i>$solvable</i><b>-&gt;{arch}</b>
<i>solvable</i><b>.arch</b>
<i>solvable</i><b>.arch</b></pre>  <pre><b>char *vendor;</b>                   /* read/write */
<i>$solvable</i><b>-&gt;{vendor}</b>
<i>solvable</i><b>.vendor</b>
<i>solvable</i><b>.vendor</b></pre> <p>Easy access to often used attributes of solvables. They are internally stored as Ids.</p>
 <pre><b>Id nameid;</b>                      /* read/write */
<i>$solvable</i><b>-&gt;{nameid}</b>
<i>solvable</i><b>.nameid</b>
<i>solvable</i><b>.nameid</b></pre>  <pre><b>Id evrid;</b>                       /* read/write */
<i>$solvable</i><b>-&gt;{evrid}</b>
<i>solvable</i><b>.evrid</b>
<i>solvable</i><b>.evrid</b></pre>  <pre><b>Id archid;</b>                      /* read/write */
<i>$solvable</i><b>-&gt;{archid}</b>
<i>solvable</i><b>.archid</b>
<i>solvable</i><b>.archid</b></pre>  <pre><b>Id vendorid;</b>                    /* read/write */
<i>$solvable</i><b>-&gt;{vendorid}</b>
<i>solvable</i><b>.vendorid</b>
<i>solvable</i><b>.vendorid</b></pre> <p>Raw interface to the ids. Useful if you want to search for a specific id and want to avoid the string compare overhead.</p> <h3>METHODS</h3> <pre><b>const char *lookup_str(Id</b> <i>keyname</i><b>)</b>
my <i>$string</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_str(</b><i>$keyname</i><b>)</b>;
<i>string</i> <b>=</b> <i>solvable</i><b>.lookup_str(</b><i>keyname</i><b>)</b>
<i>string</i> <b>=</b> <i>solvable</i><b>.lookup_str(</b><i>keyname</i><b>)</b></pre>  <pre><b>Id lookup_id(Id</b> <i>keyname</i><b>)</b>
my <i>$id</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_id(</b><i>$keyname</i><b>)</b>;
<i>id</i> <b>=</b> <i>solvable</i><b>.lookup_id(</b><i>keyname</i><b>)</b>
<i>id</i> <b>=</b> <i>solvable</i><b>.lookup_id(</b><i>keyname</i><b>)</b></pre>  <pre><b>unsigned long long lookup_num(Id</b> <i>keyname</i><b>, unsigned long long</b> <i>notfound</i> <b>= 0)</b>
my <i>$num</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_num(</b><i>$keyname</i><b>)</b>;
<i>num</i> <b>=</b> <i>solvable</i><b>.lookup_num(</b><i>keyname</i><b>)</b>
<i>num</i> <b>=</b> <i>solvable</i><b>.lookup_num(</b><i>keyname</i><b>)</b></pre>  <pre><b>bool lookup_void(Id</b> <i>keyname</i><b>)</b>
my <i>$bool</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_void(</b><i>$keyname</i><b>)</b>;
<i>bool</i> <b>=</b> <i>solvable</i><b>.lookup_void(</b><i>keyname</i><b>)</b>
<i>bool</i> <b>=</b> <i>solvable</i><b>.lookup_void(</b><i>keyname</i><b>)</b></pre>  <pre><b>Chksum lookup_checksum(Id</b> <i>keyname</i><b>)</b>
my <i>$chksum</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_checksum(</b><i>$keyname</i><b>)</b>;
<i>chksum</i> <b>=</b> <i>solvable</i><b>.lookup_checksum(</b><i>keyname</i><b>)</b>
<i>chksum</i> <b>=</b> <i>solvable</i><b>.lookup_checksum(</b><i>keyname</i><b>)</b></pre>  <pre><b>Id *lookup_idarray(Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>@ids</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_idarray(</b><i>$keyname</i><b>)</b>;
<i>ids</i> <b>=</b> <i>solvable</i><b>.lookup_idarray(</b><i>keyname</i><b>)</b>
<i>ids</i> <b>=</b> <i>solvable</i><b>.lookup_idarray(</b><i>keyname</i><b>)</b></pre>  <pre><b>Dep *lookup_deparray(Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
my <i>@deps</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_deparray(</b><i>$keyname</i><b>)</b>;
<i>deps</i> <b>=</b> <i>solvable</i><b>.lookup_deparray(</b><i>keyname</i><b>)</b>
<i>deps</i> <b>=</b> <i>solvable</i><b>.lookup_deparray(</b><i>keyname</i><b>)</b></pre> <p>Generic lookup methods. Retrieve data stored for the specific keyname. The lookup_idarray() method will return an array of Ids, use lookup_deparray if you want an array of Dependency objects instead. Some Id arrays contain two parts of data divided by a specific marker, for example the provides array uses the SOLVABLE_FILEMARKER id to store both the ids provided by the package and the ids added by the addfileprovides method. The default, -1, translates to the correct marker for the keyname and returns the first part of the array, use 1 to select the second part or 0 to retrieve all ids including the marker.</p>
 <pre><b>const char *lookup_location(unsigned int *</b><i>OUTPUT</i><b>)</b>
my <b>(</b><i>$location</i><b>,</b> <i>$mediano</i><b>) =</b> <i>$solvable</i><b>-&gt;lookup_location()</b>;
<i>location</i><b>,</b> <i>mediano</i> <b>=</b> <i>solvable</i><b>.lookup_location()</b>
<i>location</i><b>,</b> <i>mediano</i> <b>=</b> <i>solvable</i><b>.lookup_location()</b></pre> <p>Return a tuple containing the on-media location and an optional media number for multi-part repositories (e.g. repositories spawning multiple DVDs).</p>
 <pre><b>const char *lookup_sourcepkg()</b>
my <i>$sourcepkg</i> <b>=</b> <i>$solvable</i><b>-&gt;lookup_sourcepkg()</b>;
<i>sourcepkg</i> <b>=</b> <i>solvable</i><b>.lookup_sourcepkg()</b>
<i>sourcepkg</i> <b>=</b> <i>solvable</i><b>.lookup_sourcepkg()</b></pre> <p>Return a sourcepkg name associated with solvable.</p>
 <pre><b>Dataiterator Dataiterator(Id</b> <i>keyname</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$solvable</i><b>-&gt;Dataiterator(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>solvable</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>solvable</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>for my</b> <i>$d</i> <b>(</b><i>@$di</i><b>)</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i><b>:</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i></pre> <p>Iterate over the matching data elements. See the Dataiterator class for more information.</p>
 <pre><b>void add_deparray(Id</b> <i>keyname</i><b>, DepId</b> <i>dep</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
<i>$solvable</i><b>-&gt;add_deparray(</b><i>$keyname</i><b>,</b> <i>$dep</i><b>)</b>;
<i>solvable</i><b>.add_deparray(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b>
<i>solvable</i><b>.add_deparray(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b></pre> <p>Add a new dependency to the attributes stored in keyname.</p>
 <pre><b>void unset(Id</b> <i>keyname</i><b>)</b>
<i>$solvable</i><b>-&gt;unset(</b><i>$keyname</i><b>)</b>;
<i>solvable</i><b>.unset(</b><i>keyname</i><b>)</b>
<i>solvable</i><b>.unset(</b><i>keyname</i><b>)</b></pre> <p>Delete data stored for the specific keyname.</p>
 <pre><b>bool installable()</b>
<i>$solvable</i><b>-&gt;installable()</b>
<i>solvable</i><b>.installable()</b>
<i>solvable</i><b>.installable?</b></pre> <p>Return true if the solvable is installable on the system. Solvables are not installable if the system does not support their architecture.</p>
 <pre><b>bool isinstalled()</b>
<i>$solvable</i><b>-&gt;isinstalled()</b>
<i>solvable</i><b>.isinstalled()</b>
<i>solvable</i><b>.isinstalled?</b></pre> <p>Return true if the solvable is installed on the system.</p>
 <pre><b>bool identical(Solvable *</b><i>other</i><b>)</b>
<i>$solvable</i><b>-&gt;identical(</b><i>$other</i><b>)</b>
<i>solvable</i><b>.identical(</b><i>other</i><b>)</b>
<i>solvable</i><b>.identical?(</b><i>other</i><b>)</b></pre> <p>Return true if the two solvables are identical.</p>
 <pre><b>int evrcmp(Solvable *</b><i>other</i><b>)</b>
<i>$solvable</i><b>-&gt;evrcmp(</b><i>$other</i><b>)</b>
<i>solvable</i><b>.evrcmp(</b><i>other</i><b>)</b>
<i>solvable</i><b>.evrcmp(</b><i>other</i><b>)</b></pre> <p>Returns -1 if the epoch/version/release of the solvable is less than the one from the other solvable, 1 if it is greater, and 0 if they are equal. Note that &quot;equal&quot; does not mean that the evr is identical.</p>
 <pre><b>int matchesdep(Id</b> <i>keyname</i><b>, DepId</b> <i>id</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
<i>$solvable</i><b>-&gt;matchesdep(</b><i>$keyname</i><b>,</b> <i>$dep</i><b>)</b>
<i>solvable</i><b>.matchesdep(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b>
<i>solvable</i><b>.matchesdep?(</b><i>keyname</i><b>,</b> <i>dep</i><b>)</b></pre> <p>Return true if the dependencies stored in keyname match the specified dependency.</p>
 <pre><b>Selection Selection(int</b> <i>setflags</i> <b>= 0)</b>
my <i>$sel</i> <b>=</b> <i>$solvable</i><b>-&gt;Selection()</b>;
<i>sel</i> <b>=</b> <i>solvable</i><b>.Selection()</b>
<i>sel</i> <b>=</b> <i>solvable</i><b>.Selection()</b></pre> <p>Create a Selection containing just the single solvable.</p>
 <pre><b>const char *str()</b>
my <i>$str</i> <b>=</b> <i>$solvable</i><b>-&gt;str()</b>;
<i>str</i> <b>=</b> <i>$solvable</i><b>.str()</b>
<i>str</i> <b>=</b> <i>$solvable</i><b>.str()</b></pre> <p>Return a string describing the solvable. The string consists of the name, version, and architecture of the Solvable.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$solvable</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>solvable</i><b>)</b>
<i>str</i> <b>=</b> <i>solvable</i><b>.to_s</b></pre> <p>Same as calling the str() method.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$solvable1</i> <b>==</b> <i>$solvable2</i><b>)</b>
<b>if</b> <i>solvable1</i> <b>==</b> <i>solvable2</i><b>:</b>
<b>if</b> <i>solvable1</i> <b>==</b> <i>solvable2</i></pre> <p>Two solvables are equal if they are part of the same pool and have the same ids.</p> <h2>THE DATAITERATOR CLASS</h2>
<p>Dataiterators can be used to do complex string searches or to iterate over arrays. They can be created via the constructors in the Pool, Repo, and Solvable classes. The Repo and Solvable constructors will limit the search to the repository or the specific package.</p> <h3>CONSTANTS</h3>
<p><b>SEARCH_STRING</b></p>
<p>Return a match if the search string matches the value.</p>
<p><b>SEARCH_STRINGSTART</b></p>
<p>Return a match if the value starts with the search string.</p>
<p><b>SEARCH_STRINGEND</b></p>
<p>Return a match if the value ends with the search string.</p>
<p><b>SEARCH_SUBSTRING</b></p>
<p>Return a match if the search string can be matched somewhere in the value.</p>
<p><b>SEARCH_GLOB</b></p>
<p>Do a glob match of the search string against the value.</p>
<p><b>SEARCH_REGEX</b></p>
<p>Do a regular expression match of the search string against the value.</p>
<p><b>SEARCH_NOCASE</b></p>
<p>Ignore case when matching strings. Works for all the above match types.</p>
<p><b>SEARCH_FILES</b></p>
<p>Match the complete filenames of the file list, not just the base name.</p>
<p><b>SEARCH_COMPLETE_FILELIST</b></p>
<p>When matching the file list, check every file of the package not just the subset from the primary metadata.</p>
<p><b>SEARCH_CHECKSUMS</b></p>
<p>Allow the matching of checksum entries.</p> <h3>METHODS</h3> <pre><b>void prepend_keyname(Id</b> <i>keyname</i><b>)</b>;
<i>$di</i><b>-&gt;prepend_keyname(</b><i>$keyname</i><b>)</b>;
<i>di</i><b>.prepend_keyname(</b><i>keyname</i><b>)</b>
<i>di</i><b>.prepend_keyname(</b><i>keyname</i><b>)</b></pre> <p>Do a sub-search in the array stored in keyname.</p>
 <pre><b>void skip_solvable()</b>;
<i>$di</i><b>-&gt;skip_solvable()</b>;
<i>di</i><b>.skip_solvable()</b>
<i>di</i><b>.skip_solvable()</b></pre> <p>Stop matching the current solvable and advance to the next one.</p>
 <pre><b>&lt;iteration&gt;</b>
<b>for my</b> <i>$d</i> <b>(</b><i>@$di</i><b>)</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i><b>:</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i></pre> <p>Iterate through the matches. If there is a match, the object in d will be of type Datamatch.</p> <h2>THE DATAMATCH CLASS</h2>
<p>Objects of this type will be created for every value matched by a dataiterator.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                             /* read only */
<i>$d</i><b>-&gt;{pool}</b>
<i>d</i><b>.pool</b>
<i>d</i><b>.pool</b></pre> <p>Back pointer to pool.</p>
 <pre><b>Repo *repo;</b>                             /* read only */
<i>$d</i><b>-&gt;{repo}</b>
<i>d</i><b>.repo</b>
<i>d</i><b>.repo</b></pre> <p>The repository containing the matched object.</p>
 <pre><b>Solvable *solvable;</b>                     /* read only */
<i>$d</i><b>-&gt;{solvable}</b>
<i>d</i><b>.solvable</b>
<i>d</i><b>.solvable</b></pre> <p>The solvable containing the value that was matched.</p>
 <pre><b>Id solvid;</b>                              /* read only */
<i>$d</i><b>-&gt;{solvid}</b>
<i>d</i><b>.solvid</b>
<i>d</i><b>.solvid</b></pre> <p>The id of the solvable that matched.</p>
 <pre><b>Id</b> <i>key_id</i>;
<i>$d</i><b>-&gt;{</b><i>key_id</i><b>}</b>
<i>d</i><b>.key_id</b>
<i>d</i><b>.key_id</b></pre>  <pre><b>const char *</b><i>key_idstr</i>;
<i>$d</i><b>-&gt;{</b><i>key_idstr</i><b>}</b>
<i>d</i><b>.key_idstr</b>
<i>d</i><b>.key_idstr</b></pre> <p>The keyname that matched, either as id or string.</p>
 <pre><b>Id</b> <i>type_id</i>;
<i>$d</i><b>-&gt;{</b><i>type_id</i><b>}</b>
<i>d</i><b>.type_id</b>
<i>d</i><b>.type_id</b></pre>  <pre><b>const char *</b><i>type_idstr</i>;
<i>$d</i><b>-&gt;{</b><i>type_idstr</i><b>}</b>;
<i>d</i><b>.type_idstr</b>
<i>d</i><b>.type_idstr</b></pre> <p>The key type of the value that was matched, either as id or string.</p>
 <pre><b>Id</b> <i>id</i>;
<i>$d</i><b>-&gt;{id}</b>
<i>d</i><b>.id</b>
<i>d</i><b>.id</b></pre>  <pre><b>Id</b> <i>idstr</i>;
<i>$d</i><b>-&gt;{idstr}</b>
<i>d</i><b>.idstr</b>
<i>d</i><b>.idstr</b></pre> <p>The Id of the value that was matched (only valid for id types), either as id or string.</p>
 <pre><b>Dep *dep;</b>                               /* read only */
<i>$d</i><b>-&gt;{dep}</b>
<i>d</i><b>.dep</b>
<i>d</i><b>.dep</b></pre> <p>The id of the value that was matched converted to a dependency object.</p>
 <pre><b>const char *</b><i>str</i>;
<i>$d</i><b>-&gt;{str}</b>
<i>d</i><b>.str</b>
<i>d</i><b>.str</b></pre> <p>The string value that was matched (only valid for string types).</p>
 <pre><b>unsigned long long</b> <i>num</i>;
<i>$d</i><b>-&gt;{num}</b>
<i>d</i><b>.num</b>
<i>d</i><b>.num</b></pre> <p>The numeric value that was matched (only valid for numeric types).</p>
 <pre><b>unsigned int</b> <i>num2</i>;
<i>$d</i><b>-&gt;{num2}</b>
<i>d</i><b>.num2</b>
<i>d</i><b>.num2</b></pre> <p>The secondary numeric value that was matched (only valid for types containing two values).</p>
 <pre><b>unsigned int</b> <i>binary</i>;
<i>$d</i><b>-&gt;{binary}</b>
<i>d</i><b>.binary</b>
<i>d</i><b>.binary</b></pre> <p>The value in binary form, useful for checksums and other data that cannot be represented as a string.</p> <h3>METHODS</h3> <pre><b>Datapos pos()</b>
my <i>$pos</i> <b>=</b> <i>$d</i><b>-&gt;pos()</b>;
<i>pos</i> <b>=</b> <i>d</i><b>.pos()</b>
<i>pos</i> <b>=</b> <i>d</i><b>.pos()</b></pre> <p>The position object of the current match. It can be used to do sub-searches starting at the match (if it is of an array type). See the Datapos class for more information.</p>
 <pre><b>Datapos parentpos()</b>
my <i>$pos</i> <b>=</b> <i>$d</i><b>-&gt;parentpos()</b>;
<i>pos</i> <b>=</b> <i>d</i><b>.parentpos()</b>
<i>pos</i> <b>=</b> <i>d</i><b>.parentpos()</b></pre> <p>The position object of the array containing the current match. It can be used to do sub-searches, see the Datapos class for more information.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$d</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>d</i><b>)</b>
<i>str</i> <b>=</b> <i>d</i><b>.to_s</b></pre> <p>Return the stringification of the matched value. Stringification depends on the search flags, for file list entries it will return just the base name unless SEARCH_FILES is used, for checksums it will return an empty string unless SEARCH_CHECKSUMS is used. Numeric values are currently stringified to an empty string.</p> <h2>THE SELECTION CLASS</h2>
<p>Selections are a way to easily deal with sets of packages. There are multiple constructors to create them, the most useful is probably the select() method in the Pool class.</p> <h3>CONSTANTS</h3>
<p><b>SELECTION_NAME</b></p>
<p>Create the selection by matching package names.</p>
<p><b>SELECTION_PROVIDES</b></p>
<p>Create the selection by matching package provides.</p>
<p><b>SELECTION_FILELIST</b></p>
<p>Create the selection by matching package files.</p>
<p><b>SELECTION_CANON</b></p>
<p>Create the selection by matching the canonical representation of the package. This is normally a combination of the name, the version, and the architecture of a package.</p>
<p><b>SELECTION_DOTARCH</b></p>
<p>Allow an &quot;.&lt;architecture&gt;&quot; suffix when matching names or provides.</p>
<p><b>SELECTION_REL</b></p>
<p>Allow the specification of a relation when matching names or dependencies, e.g. &quot;name &gt;= 1.2&quot;.</p>
<p><b>SELECTION_GLOB</b></p>
<p>Allow glob matching for package names, package provides, and file names.</p>
<p><b>SELECTION_NOCASE</b></p>
<p>Ignore case when matching package names, package provides, and file names.</p>
<p><b>SELECTION_FLAT</b></p>
<p>Return only one selection element describing the selected packages. The default is to create multiple elements for all globbed packages. Multiple elements are useful if you want to turn the selection into an install job, in that case you want an install job for every globbed package.</p>
<p><b>SELECTION_SKIP_KIND</b></p>
<p>Remove a &quot;packagekind:&quot; prefix from the package names.</p>
<p><b>SELECTION_MATCH_DEPSTR</b></p>
<p>When matching dependencies, do a string match on the result of dep2str instead of using the normal dependency intersect algorithm.</p>
<p><b>SELECTION_INSTALLED_ONLY</b></p>
<p>Limit the package search to installed packages.</p>
<p><b>SELECTION_SOURCE_ONLY</b></p>
<p>Limit the package search to source packages only.</p>
<p><b>SELECTION_WITH_SOURCE</b></p>
<p>Extend the package search to also match source packages. The default is only to match binary packages.</p>
<p><b>SELECTION_WITH_DISABLED</b></p>
<p>Extend the package search to also include disabled packages.</p>
<p><b>SELECTION_WITH_BADARCH</b></p>
<p>Extend the package search to also include packages that are not installable on the configured architecture.</p>
<p><b>SELECTION_WITH_ALL</b></p>
<p>Shortcut for selecting the three modifiers above.</p>
<p><b>SELECTION_ADD</b></p>
<p>Add the result of the match to the current selection instead of replacing it.</p>
<p><b>SELECTION_SUBTRACT</b></p>
<p>Remove the result of the match to the current selection instead of replacing it.</p>
<p><b>SELECTION_FILTER</b></p>
<p>Intersect the result of the match to the current selection instead of replacing it.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                             /* read only */
<i>$d</i><b>-&gt;{pool}</b>
<i>d</i><b>.pool</b>
<i>d</i><b>.pool</b></pre> <p>Back pointer to pool.</p>
 <pre><b>int flags;</b>                              /* read only */
<i>$sel</i><b>-&gt;{flags}</b>
<i>flags</i> <b>=</b> <i>sel</i><b>.flags</b>
<i>flags</i> <b>=</b> <i>sel</i><b>.flags</b></pre> <p>The result flags of the selection. The flags are a subset of the ones used when creating the selection, they describe which method was used to get the result. For example, if you create the selection with “SELECTION_NAME | SELECTION_PROVIDES”, the resulting flags will either be SELECTION_NAME or SELECTION_PROVIDES depending if there was a package that matched the name or not. If there was no match at all, the flags will be zero.</p> <h3>METHODS</h3> <pre><b>bool isempty()</b>
<i>$sel</i><b>-&gt;isempty()</b>
<i>sel</i><b>.isempty()</b>
<i>sel</i><b>.isempty?</b></pre> <p>Return true if the selection is empty, i.e. no package could be matched.</p>
 <pre><b>Selection clone(int</b> <i>flags</i> <b>= 0)</b>
my <i>$cloned</i> <b>=</b> <i>$sel</i><b>-&gt;clone()</b>;
<i>cloned</i> <b>=</b> <i>sel</i><b>.clone()</b>
<i>cloned</i> <b>=</b> <i>sel</i><b>.clone()</b></pre> <p>Return a copy of a selection.</p>
 <pre><b>void filter(Selection *</b><i>other</i><b>)</b>
<i>$sel</i><b>-&gt;filter(</b><i>$other</i><b>)</b>;
<i>sel</i><b>.filter(</b><i>other</i><b>)</b>
<i>sel</i><b>.filter(</b><i>other</i><b>)</b></pre> <p>Intersect two selections. Packages will only stay in the selection if there are also included in the other selecting. Does an in-place modification.</p>
 <pre><b>void add(Selection *</b><i>other</i><b>)</b>
<i>$sel</i><b>-&gt;add(</b><i>$other</i><b>)</b>;
<i>sel</i><b>.add(</b><i>other</i><b>)</b>
<i>sel</i><b>.add(</b><i>other</i><b>)</b></pre> <p>Build the union of two selections. All packages of the other selection will be added to the set of packages of the selection object. Does an in-place modification. Note that the selection flags are no longer meaningful after the add operation.</p>
 <pre><b>void subtract(Selection *</b><i>other</i><b>)</b>
<i>$sel</i><b>-&gt;subtract(</b><i>$other</i><b>)</b>;
<i>sel</i><b>.subtract(</b><i>other</i><b>)</b>
<i>sel</i><b>.subtract(</b><i>other</i><b>)</b></pre> <p>Remove the packages of the other selection from the packages of the selection object. Does an in-place modification.</p>
 <pre><b>void add_raw(Id</b> <i>how</i><b>, Id</b> <i>what</i><b>)</b>
<i>$sel</i><b>-&gt;add_raw(</b><i>$how</i><b>,</b> <i>$what</i><b>)</b>;
<i>sel</i><b>.add_raw(</b><i>how</i><b>,</b> <i>what</i><b>)</b>
<i>sel</i><b>.add_raw(</b><i>how</i><b>,</b> <i>what</i><b>)</b></pre> <p>Add a raw element to the selection. Check the Job class for information about the how and what parameters. Note that the selection flags are no longer meaningful after the add_raw operation.</p>
 <pre><b>Job *jobs(int</b> <i>action</i><b>)</b>
my <i>@jobs</i> <b>=</b> <i>$sel</i><b>-&gt;jobs(</b><i>$action</i><b>)</b>;
<i>jobs</i> <b>=</b> <i>sel</i><b>.jobs(</b><i>action</i><b>)</b>
<i>jobs</i> <b>=</b> <i>sel</i><b>.jobs(</b><i>action</i><b>)</b></pre> <p>Convert a selection into an array of Job objects. The action parameter is or-ed to the “how” part of the job, it describes the type of job (e.g. install, erase). See the Job class for the action and action modifier constants.</p>
 <pre><b>Solvable *solvables()</b>
my <i>@solvables</i> <b>=</b> <i>$sel</i><b>-&gt;solvables()</b>;
<i>solvables</i> <b>=</b> <i>sel</i><b>.solvables()</b>
<i>solvables</i> <b>=</b> <i>sel</i><b>.solvables()</b></pre> <p>Convert a selection into an array of Solvable objects.</p>
 <pre><b>void select(const char *</b><i>name</i><b>, int</b> <i>flags</i><b>)</b>
<i>$sel</i><b>-&gt;select(</b><i>$name</i><b>,</b> <i>$flags</i><b>)</b>;
<i>sel</i><b>.select(</b><i>name</i><b>,</b> <i>flags</i><b>)</b>
<i>sel</i><b>.select(</b><i>name</i><b>,</b> <i>flags</i><b>)</b></pre> <p>Do a select operation and combine the result with the current selection. You can choose the desired combination method by using either the SELECTION_ADD, SELECTION_SUBTRACT, or SELECTION_FILTER flag. If none of the flags are used, SELECTION_FILTER|SELECTION_WITH_ALL is assumed.</p>
 <pre><b>void matchdeps(const char *</b><i>name</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
<i>$sel</i><b>-&gt;matchdeps(</b><i>$name</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i><b>.matchdeps(</b><i>name</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i><b>.matchdeps(</b><i>name</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Do a matchdeps operation and combine the result with the current selection.</p>
 <pre><b>void matchdepid(DepId</b> <i>dep</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
<i>$sel</i><b>-&gt;matchdepid(</b><i>$dep</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i><b>.matchdepid(</b><i>dep</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i><b>.matchdepid(</b><i>dep</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Do a matchdepid operation and combine the result with the current selection.</p>
 <pre><b>void matchsolvable(Solvable</b> <i>solvable</i><b>, int</b> <i>flags</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>marker</i> <b>= -1)</b>
<i>$sel</i><b>-&gt;matchsolvable(</b><i>$solvable</i><b>,</b> <i>$flags</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>sel</i><b>.matchsolvable(</b><i>solvable</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b>
<i>sel</i><b>.matchsolvable(</b><i>solvable</i><b>,</b> <i>flags</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Do a matchsolvable operation and combine the result with the current selection.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$sel</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>sel</i><b>)</b>
<i>str</i> <b>=</b> <i>sel</i><b>.to_s</b></pre> <p>Return a string describing the selection.</p> <h2>THE JOB CLASS</h2>
<p>Jobs are the way to specify to the dependency solver what to do. Most of the times jobs will get created by calling the jobs() method on a Selection object, but there is also a Job() constructor in the Pool class.</p> <h3>CONSTANTS</h3>
<p>Selection constants:</p>
<p><b>SOLVER_SOLVABLE</b></p>
<p>The “what” part is the id of a solvable.</p>
<p><b>SOLVER_SOLVABLE_NAME</b></p>
<p>The “what” part is the id of a package name.</p>
<p><b>SOLVER_SOLVABLE_PROVIDES</b></p>
<p>The “what” part is the id of a package provides.</p>
<p><b>SOLVER_SOLVABLE_ONE_OF</b></p>
<p>The “what” part is an offset into the “whatprovides” data, created by calling the towhatprovides() pool method.</p>
<p><b>SOLVER_SOLVABLE_REPO</b></p>
<p>The “what” part is the id of a repository.</p>
<p><b>SOLVER_SOLVABLE_ALL</b></p>
<p>The “what” part is ignored, all packages are selected.</p>
<p><b>SOLVER_SOLVABLE_SELECTMASK</b></p>
<p>A mask containing all the above selection bits.</p>
<p>Action constants:</p>
<p><b>SOLVER_NOOP</b></p>
<p>Do nothing.</p>
<p><b>SOLVER_INSTALL</b></p>
<p>Install a package of the specified set of packages. It tries to install the best matching package (i.e. the highest version of the packages from the repositories with the highest priority).</p>
<p><b>SOLVER_ERASE</b></p>
<p>Erase all of the packages from the specified set. If a package is not installed, erasing it will keep it from getting installed.</p>
<p><b>SOLVER_UPDATE</b></p>
<p>Update the matching installed packages to their best version. If none of the specified packages are installed, try to update the installed packages to the specified versions. See the section about targeted updates about more information.</p>
<p><b>SOLVER_WEAKENDEPS</b></p>
<p>Allow one to break the dependencies of the matching packages. Handle with care.</p>
<p><b>SOLVER_MULTIVERSION</b></p>
<p>Mark the matched packages for multiversion install. If they get to be installed because of some other job, the installation will keep the old version of the package installed (for rpm this is done by using “-i” instead of “-U”).</p>
<p><b>SOLVER_LOCK</b></p>
<p>Do not change the state of the matched packages, i.e. when they are installed they stay installed, if not they are not selected for installation.</p>
<p><b>SOLVER_DISTUPGRADE</b></p>
<p>Update the matching installed packages to the best version included in one of the repositories. After this operation, all come from one of the available repositories except orphaned packages. Orphaned packages are packages that have no relation to the packages in the repositories, i.e. no package in the repositories have the same name or obsolete the orphaned package. This action brings the installed packages in sync with the ones in the repository. By default it also turns of arch/vendor/version locking for the affected packages to simulate a fresh installation. This means that distupgrade can actually downgrade packages if only lower versions of a package are available in the repositories. You can tweak this behavior with the SOLVER_FLAG_DUP_ solver flags.</p>
<p><b>SOLVER_DROP_ORPHANED</b></p>
<p>Erase all the matching installed packages if they are orphaned. This only makes sense if there is a “distupgrade all packages” job. The default is to erase orphaned packages only if they block the installation of other packages.</p>
<p><b>SOLVER_VERIFY</b></p>
<p>Fix dependency problems of matching installed packages. The default is to ignore dependency problems for installed packages.</p>
<p><b>SOLVER_USERINSTALLED</b></p>
<p>The matching installed packages are considered to be installed by a user, thus not installed to fulfill some dependency. This is needed input for the calculation of unneeded packages for jobs that have the SOLVER_CLEANDEPS flag set.</p>
<p><b>SOLVER_ALLOWUNINSTALL</b></p>
<p>Allow the solver to deinstall the matching installed packages if they get into the way of resolving a dependency. This is like the SOLVER_FLAG_ALLOW_UNINSTALL flag, but limited to a specific set of packages.</p>
<p><b>SOLVER_FAVOR</b></p>
<p>Prefer the specified packages if the solver encounters an alternative. If a job contains multiple matching favor/disfavor elements, the last one takes precedence.</p>
<p><b>SOLVER_DISFAVOR</b></p>
<p>Avoid the specified packages if the solver encounters an alternative. This can also be used to block recommended or supplemented packages from being installed.</p>
<p><b>SOLVER_EXCLUDEFROMWEAK</b></p>
<p>Avoid the specified packages to satisfy recommended or supplemented dependencies. Unlike SOLVER_DISFAVOR, it does not interfere with other rules.</p>
<p><b>SOLVER_JOBMASK</b></p>
<p>A mask containing all the above action bits.</p>
<p>Action modifier constants:</p>
<p><b>SOLVER_WEAK</b></p>
<p>Makes the job a weak job. The solver tries to fulfill weak jobs, but does not report a problem if it is not possible to do so.</p>
<p><b>SOLVER_ESSENTIAL</b></p>
<p>Makes the job an essential job. If there is a problem with the job, the solver will not propose to remove the job as one solution (unless all other solutions are also to remove essential jobs).</p>
<p><b>SOLVER_CLEANDEPS</b></p>
<p>The solver will try to also erase all packages dragged in through dependencies when erasing the package. This needs SOLVER_USERINSTALLED jobs to maximize user satisfaction.</p>
<p><b>SOLVER_FORCEBEST</b></p>
<p>Insist on the best package for install, update, and distupgrade jobs. If this flag is not used, the solver will use the second-best package if the best package cannot be installed for some reason. When this flag is used, the solver will generate a problem instead.</p>
<p><b>SOLVER_TARGETED</b></p>
<p>Forces targeted operation update and distupgrade jobs. See the section about targeted updates about more information.</p>
<p>Set constants.</p>
<p><b>SOLVER_SETEV</b></p>
<p>The job specified the exact epoch and version of the package set.</p>
<p><b>SOLVER_SETEVR</b></p>
<p>The job specified the exact epoch, version, and release of the package set.</p>
<p><b>SOLVER_SETARCH</b></p>
<p>The job specified the exact architecture of the packages from the set.</p>
<p><b>SOLVER_SETVENDOR</b></p>
<p>The job specified the exact vendor of the packages from the set.</p>
<p><b>SOLVER_SETREPO</b></p>
<p>The job specified the exact repository of the packages from the set.</p>
<p><b>SOLVER_SETNAME</b></p>
<p>The job specified the exact name of the packages from the set.</p>
<p><b>SOLVER_NOAUTOSET</b></p>
<p>Turn of automatic set flag generation for SOLVER_SOLVABLE jobs.</p>
<p><b>SOLVER_SETMASK</b></p>
<p>A mask containing all the above set bits.</p>
<p>See the section about set bits for more information.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                             /* read only */
<i>$job</i><b>-&gt;{pool}</b>
<i>d</i><b>.pool</b>
<i>d</i><b>.pool</b></pre> <p>Back pointer to pool.</p>
 <pre><b>Id how;</b>                                 /* read/write */
<i>$job</i><b>-&gt;{how}</b>
<i>d</i><b>.how</b>
<i>d</i><b>.how</b></pre> <p>Union of the selection, action, action modifier, and set flags. The selection part describes the semantics of the “what” Id.</p>
 <pre><b>Id what;</b>                                /* read/write */
<i>$job</i><b>-&gt;{what}</b>
<i>d</i><b>.what</b>
<i>d</i><b>.what</b></pre> <p>Id describing the set of packages, the meaning depends on the selection part of the “how” attribute.</p> <h3>METHODS</h3> <pre><b>Solvable *solvables()</b>
my <i>@solvables</i> <b>=</b> <i>$job</i><b>-&gt;solvables()</b>;
<i>solvables</i> <b>=</b> <i>job</i><b>.solvables()</b>
<i>solvables</i> <b>=</b> <i>job</i><b>.solvables()</b></pre> <p>Return the set of solvables of the job as an array of Solvable objects.</p>
 <pre><b>bool isemptyupdate()</b>
<i>$job</i><b>-&gt;isemptyupdate()</b>
<i>job</i><b>.isemptyupdate()</b>
<i>job</i><b>.isemptyupdate?</b></pre> <p>Convenience function to find out if the job describes an update job with no matching packages, i.e. a job that does nothing. Some package managers like “zypper” like to turn those jobs into install jobs, i.e. an update of a not-installed package will result into the installation of the package.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$job</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>job</i><b>)</b>
<i>str</i> <b>=</b> <i>job</i><b>.to_s</b></pre> <p>Return a string describing the job.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$job1</i> <b>==</b> <i>$job2</i><b>)</b>
<b>if</b> <i>job1</i> <b>==</b> <i>job2</i><b>:</b>
<b>if</b> <i>job1</i> <b>==</b> <i>job2</i></pre> <p>Two jobs are equal if they belong to the same pool and both the “how” and the “what” attributes are the same.</p> <h3>TARGETED UPDATES</h3>
<p>Libsolv has two modes for upgrades and distupgrade: targeted and untargeted. Untargeted mode means that the installed packages from the specified set will be updated to the best version. Targeted means that packages that can be updated to a package in the specified set will be updated to the best package of the set.</p>
<p>Here’s an example to explain the subtle difference. Suppose that you have package A installed in version &quot;1.1&quot;, &quot;A-1.2&quot; is available in one of the repositories and there is also package &quot;B&quot; that obsoletes package A.</p>
<p>An untargeted update of &quot;A&quot; will update the installed &quot;A-1.1&quot; to package &quot;B&quot;, because that is the newest version (B obsoletes A and is thus newer).</p>
<p>A targeted update of &quot;A&quot; will update &quot;A-1.1&quot; to &quot;A-1.2&quot;, as the set of packages contains both &quot;A-1.1&quot; and &quot;A-1.2&quot;, and &quot;A-1.2&quot; is the newer one.</p>
<p>An untargeted update of &quot;B&quot; will do nothing, as &quot;B&quot; is not installed.</p>
<p>An targeted update of &quot;B&quot; will update &quot;A-1.1&quot; to &quot;B&quot;.</p>
<p>Note that the default is to do &quot;auto-targeting&quot;, thus if the specified set of packages does not include an installed package, the solver will assume targeted operation even if SOLVER_TARGETED is not used.</p>
<p>This mostly matches the intent of the user, with one exception: In the example above, an update of &quot;A-1.2&quot; will update &quot;A-1.1&quot; to &quot;A-1.2&quot; (targeted mode), but a second update of &quot;A-1.2&quot; will suddenly update to &quot;B&quot;, as untargeted mode is chosen because &quot;A-1.2&quot; is now installed.</p>
<p>If you want to have full control over when targeting mode is chosen, turn off auto-targeting with the SOLVER_FLAG_NO_AUTOTARGET solver option. In that case, all updates are considered to be untargeted unless they include the SOLVER_TARGETED flag.</p> <h3>SET BITS</h3>
<p>Set bits specify which parts of the specified packages where specified by the user. It is used by the solver when checking if an operation is allowed or not. For example, the solver will normally not allow the downgrade of an installed package. But it will not report a problem if the SOLVER_SETEVR flag is used, as it then assumes that the user specified the exact version and thus knows what he is doing.</p>
<p>So if a package &quot;screen-1-1&quot; is installed for the x86_64 architecture and version &quot;2-1&quot; is only available for the i586 architecture, installing package &quot;screen-2.1&quot; will ask the user for confirmation because of the different architecture. When using the Selection class to create jobs the set bits are automatically added, e.g. selecting “screen.i586” will automatically add SOLVER_SETARCH, and thus no problem will be reported.</p> <h2>THE SOLVER CLASS</h2>
<p>Dependency solving is what this library is about. A solver object is needed for solving to store the result of the solver run. The solver object can be used multiple times for different jobs, reusing it allows the solver to re-use the dependency rules it already computed.</p> <h3>CONSTANTS</h3>
<p>Flags to modify some of the solver’s behavior:</p>
<p><b>SOLVER_FLAG_ALLOW_DOWNGRADE</b></p>
<p>Allow the solver to downgrade packages without asking for confirmation (i.e. reporting a problem).</p>
<p><b>SOLVER_FLAG_ALLOW_ARCHCHANGE</b></p>
<p>Allow the solver to change the architecture of an installed package without asking for confirmation. Note that changes to/from noarch are always considered to be allowed.</p>
<p><b>SOLVER_FLAG_ALLOW_VENDORCHANGE</b></p>
<p>Allow the solver to change the vendor of an installed package without asking for confirmation. Each vendor is part of one or more vendor equivalence classes, normally installed packages may only change their vendor if the new vendor shares at least one equivalence class.</p>
<p><b>SOLVER_FLAG_ALLOW_NAMECHANGE</b></p>
<p>Allow the solver to change the name of an installed package, i.e. install a package with a different name that obsoletes the installed package. This option is on by default.</p>
<p><b>SOLVER_FLAG_ALLOW_UNINSTALL</b></p>
<p>Allow the solver to erase installed packages to fulfill the jobs. This flag also includes the above flags. You may want to set this flag if you only have SOLVER_ERASE jobs, as in that case it’s better for the user to check the transaction overview instead of approving every single package that needs to be erased.</p>
<p><b>SOLVER_FLAG_DUP_ALLOW_DOWNGRADE</b></p>
<p>Like SOLVER_FLAG_ALLOW_DOWNGRADE, but used in distupgrade mode.</p>
<p><b>SOLVER_FLAG_DUP_ALLOW_ARCHCHANGE</b></p>
<p>Like SOLVER_FLAG_ALLOW_ARCHCHANGE, but used in distupgrade mode.</p>
<p><b>SOLVER_FLAG_DUP_ALLOW_VENDORCHANGE</b></p>
<p>Like SOLVER_FLAG_ALLOW_VENDORCHANGE, but used in distupgrade mode.</p>
<p><b>SOLVER_FLAG_DUP_ALLOW_NAMECHANGE</b></p>
<p>Like SOLVER_FLAG_ALLOW_NAMECHANGE, but used in distupgrade mode.</p>
<p><b>SOLVER_FLAG_NO_UPDATEPROVIDE</b></p>
<p>If multiple packages obsolete an installed package, the solver checks the provides of every such package and ignores all packages that do not provide the installed package name. Thus, you can have an official update candidate that provides the old name, and other packages that also obsolete the package but are not considered for updating. If you cannot use this feature, you can turn it off by setting this flag.</p>
<p><b>SOLVER_FLAG_NEED_UPDATEPROVIDE</b></p>
<p>This is somewhat the opposite of SOLVER_FLAG_NO_UPDATEPROVIDE: Only packages that provide the installed package names are considered for updating.</p>
<p><b>SOLVER_FLAG_SPLITPROVIDES</b></p>
<p>Make the solver aware of special provides of the form “&lt;packagename&gt;:&lt;path&gt;” used in SUSE systems to support package splits.</p>
<p><b>SOLVER_FLAG_IGNORE_RECOMMENDED</b></p>
<p>Do not process optional (aka weak) dependencies.</p>
<p><b>SOLVER_FLAG_STRONG_RECOMMENDS</b></p>
<p>Make the solver backtrack to satisfy Recommends dependencies (e.g., update packages, choose different alternatives, etc.). With this flag, Recommends function like Requires, which can be broken. You can use this feature to allow the solver to install weak dependencies, even if it requires updating currently installed packages.</p>
<p><b>SOLVER_FLAG_ADD_ALREADY_RECOMMENDED</b></p>
<p>Install recommended or supplemented packages even if they have no connection to the current transaction. You can use this feature to implement a simple way for the user to install new recommended packages that were not available in the past.</p>
<p><b>SOLVER_FLAG_NO_INFARCHCHECK</b></p>
<p>Turn off the inferior architecture checking that is normally done by the solver. Normally, the solver allows only the installation of packages from the &quot;best&quot; architecture if a package is available for multiple architectures.</p>
<p><b>SOLVER_FLAG_BEST_OBEY_POLICY</b></p>
<p>Make the SOLVER_FORCEBEST job option consider only packages that meet the policies for installed packages, i.e. no downgrades, no architecture change, no vendor change (see the first flags of this section). If the flag is not specified, the solver will enforce the installation of the best package ignoring the installed packages, which may conflict with the set policy.</p>
<p><b>SOLVER_FLAG_NO_AUTOTARGET</b></p>
<p>Do not enable auto-targeting up update and distupgrade jobs. See the section on targeted updates for more information.</p>
<p><b>SOLVER_FLAG_KEEP_ORPHANS</b></p>
<p>Do not allow orphaned packages to be deinstalled if they get in the way of resolving other packages.</p>
<p><b>SOLVER_FLAG_BREAK_ORPHANS</b></p>
<p>Ignore dependencies of orphaned packages that get in the way of resolving non-orphaned ones. Setting the flag might result in no longer working packages in case they are orphaned.</p>
<p><b>SOLVER_FLAG_FOCUS_INSTALLED</b></p>
<p>Resolve installed packages before resolving the given jobs. Setting this flag means that the solver will prefer picking a package version that fits the other installed packages over updating installed packages.</p>
<p><b>SOLVER_FLAG_FOCUS_BEST</b></p>
<p>First resolve the given jobs, then the dependencies of the resulting packages, then resolve all already installed packages. This will result in more packages being updated as when the flag is not used.</p>
<p><b>SOLVER_FLAG_FOCUS_NEW</b></p>
<p>First resolve the given jobs, then the dependencies of the resulting packages ignoreing the ones provided by currently installed packages. After that resolve all already installed packages. This is similar to SOLVER_FLAG_FOCUS_BEST but less aggressive in updating packages.</p>
<p><b>SOLVER_FLAG_INSTALL_ALSO_UPDATES</b></p>
<p>Update the package if a job is already fulfilled by an installed package.</p>
<p><b>SOLVER_FLAG_YUM_OBSOLETES</b></p>
<p>Turn on yum-like package split handling. See the yum documentation for more details.</p>
<p><b>SOLVER_FLAG_URPM_REORDER</b></p>
<p>Turn on urpm like package reordering for kernel packages. See the urpm documentation for more details.</p>
<p>Basic rule types:</p>
<p><b>SOLVER_RULE_UNKNOWN</b></p>
<p>A rule of an unknown class. You should never encounter those.</p>
<p><b>SOLVER_RULE_PKG</b></p>
<p>A rule generated because of a package dependency.</p>
<p><b>SOLVER_RULE_UPDATE</b></p>
<p>A rule to implement the update policy of installed packages. Every installed package has an update rule that consists of the packages that may replace the installed package.</p>
<p><b>SOLVER_RULE_FEATURE</b></p>
<p>Feature rules are fallback rules used when an update rule is disabled. They include all packages that may replace the installed package ignoring the update policy, i.e. they contain downgrades, arch changes and so on. Without them, the solver would simply erase installed packages if their update rule gets disabled.</p>
<p><b>SOLVER_RULE_JOB</b></p>
<p>Job rules implement the job given to the solver.</p>
<p><b>SOLVER_RULE_DISTUPGRADE</b></p>
<p>These are simple negative assertions that make sure that only packages are kept that are also available in one of the repositories.</p>
<p><b>SOLVER_RULE_INFARCH</b></p>
<p>Infarch rules are also negative assertions, they disallow the installation of packages when there are packages of the same name but with a better architecture.</p>
<p><b>SOLVER_RULE_CHOICE</b></p>
<p>Choice rules are used to make sure that the solver prefers updating to installing different packages when some dependency is provided by multiple packages with different names. The solver may always break choice rules, so you will not see them when a problem is found.</p>
<p><b>SOLVER_RULE_LEARNT</b></p>
<p>These rules are generated by the solver to keep it from running into the same problem multiple times when it has to backtrack. They are the main reason why a sat solver is faster than other dependency solver implementations.</p>
<p>Special dependency rule types:</p>
<p><b>SOLVER_RULE_PKG_NOT_INSTALLABLE</b></p>
<p>This rule was added to prevent the installation of a package of an architecture that does not work on the system.</p>
<p><b>SOLVER_RULE_PKG_NOTHING_PROVIDES_DEP</b></p>
<p>The package contains a required dependency which was not provided by any package.</p>
<p><b>SOLVER_RULE_PKG_REQUIRES</b></p>
<p>The package contains a required dependency which was provided by at least one package.</p>
<p><b>SOLVER_RULE_PKG_SELF_CONFLICT</b></p>
<p>The package conflicts with itself. This is not allowed by older rpm versions.</p>
<p><b>SOLVER_RULE_PKG_CONFLICTS</b></p>
<p>The package conflices with some other package.</p>
<p><b>SOLVER_RULE_PKG_SAME_NAME</b></p>
<p>This rules make sure that only one version of a package is installed in the system.</p>
<p><b>SOLVER_RULE_PKG_OBSOLETES</b></p>
<p>To fulfill the dependencies two packages need to be installed, but one of the packages obsoletes the other one.</p>
<p><b>SOLVER_RULE_PKG_IMPLICIT_OBSOLETES</b></p>
<p>To fulfill the dependencies two packages need to be installed, but one of the packages has provides a dependency that is obsoleted by the other one. See the POOL_FLAG_IMPLICITOBSOLETEUSESPROVIDES flag.</p>
<p><b>SOLVER_RULE_PKG_INSTALLED_OBSOLETES</b></p>
<p>To fulfill the dependencies a package needs to be installed that is obsoleted by an installed package. See the POOL_FLAG_NOINSTALLEDOBSOLETES flag.</p>
<p><b>SOLVER_RULE_PKG_RECOMMENDS</b></p>
<p>The package contains a recommended dependency.</p>
<p><b>SOLVER_RULE_PKG_SUPPLEMENTS</b></p>
<p>The package contains a dependency to specify it supplements another package.</p>
<p><b>SOLVER_RULE_PKG_CONSTRAINS</b></p>
<p>The package contains a constraint against some other package (disttype conda).</p>
<p><b>SOLVER_RULE_JOB_NOTHING_PROVIDES_DEP</b></p>
<p>The user asked for installation of a package providing a specific dependency, but no available package provides it.</p>
<p><b>SOLVER_RULE_JOB_UNKNOWN_PACKAGE</b></p>
<p>The user asked for installation of a package with a specific name, but no available package has that name.</p>
<p><b>SOLVER_RULE_JOB_PROVIDED_BY_SYSTEM</b></p>
<p>The user asked for the erasure of a dependency that is provided by the system (i.e. for special hardware or language dependencies), this cannot be done with a job.</p>
<p><b>SOLVER_RULE_JOB_UNSUPPORTED</b></p>
<p>The user asked for something that is not yet implemented, e.g. the installation of all packages at once.</p>
<p>Policy error constants</p>
<p><b>POLICY_ILLEGAL_DOWNGRADE</b></p>
<p>The solver ask for permission before downgrading packages.</p>
<p><b>POLICY_ILLEGAL_ARCHCHANGE</b></p>
<p>The solver ask for permission before changing the architecture of installed packages.</p>
<p><b>POLICY_ILLEGAL_VENDORCHANGE</b></p>
<p>The solver ask for permission before changing the vendor of installed packages.</p>
<p><b>POLICY_ILLEGAL_NAMECHANGE</b></p>
<p>The solver ask for permission before replacing an installed packages with a package that has a different name.</p>
<p>Solution element type constants</p>
<p><b>SOLVER_SOLUTION_JOB</b></p>
<p>The problem can be solved by removing the specified job.</p>
<p><b>SOLVER_SOLUTION_POOLJOB</b></p>
<p>The problem can be solved by removing the specified job that is defined in the pool.</p>
<p><b>SOLVER_SOLUTION_INFARCH</b></p>
<p>The problem can be solved by allowing the installation of the specified package with an inferior architecture.</p>
<p><b>SOLVER_SOLUTION_DISTUPGRADE</b></p>
<p>The problem can be solved by allowing to keep the specified package installed.</p>
<p><b>SOLVER_SOLUTION_BEST</b></p>
<p>The problem can be solved by allowing to install the specified package that is not the best available package.</p>
<p><b>SOLVER_SOLUTION_ERASE</b></p>
<p>The problem can be solved by allowing to erase the specified package.</p>
<p><b>SOLVER_SOLUTION_REPLACE</b></p>
<p>The problem can be solved by allowing to replace the package with some other package.</p>
<p><b>SOLVER_SOLUTION_REPLACE_DOWNGRADE</b></p>
<p>The problem can be solved by allowing to replace the package with some other package that has a lower version.</p>
<p><b>SOLVER_SOLUTION_REPLACE_ARCHCHANGE</b></p>
<p>The problem can be solved by allowing to replace the package with some other package that has a different architecture.</p>
<p><b>SOLVER_SOLUTION_REPLACE_VENDORCHANGE</b></p>
<p>The problem can be solved by allowing to replace the package with some other package that has a different vendor.</p>
<p><b>SOLVER_SOLUTION_REPLACE_NAMECHANGE</b></p>
<p>The problem can be solved by allowing to replace the package with some other package that has a different name.</p>
<p>Reason constants</p>
<p><b>SOLVER_REASON_UNRELATED</b></p>
<p>The package status did not change as it was not related to any job.</p>
<p><b>SOLVER_REASON_UNIT_RULE</b></p>
<p>The package was installed/erased/kept because of a unit rule, i.e. a rule where all literals but one were false.</p>
<p><b>SOLVER_REASON_KEEP_INSTALLED</b></p>
<p>The package was chosen when trying to keep as many packages installed as possible.</p>
<p><b>SOLVER_REASON_RESOLVE_JOB</b></p>
<p>The decision happened to fulfill a job rule.</p>
<p><b>SOLVER_REASON_UPDATE_INSTALLED</b></p>
<p>The decision happened to fulfill a package update request.</p>
<p><b>SOLVER_REASON_CLEANDEPS_ERASE</b></p>
<p>The package was erased when cleaning up dependencies from other erased packages.</p>
<p><b>SOLVER_REASON_RESOLVE</b></p>
<p>The package was installed to fulfill package dependencies.</p>
<p><b>SOLVER_REASON_WEAKDEP</b></p>
<p>The package was installed because of a weak dependency (Recommends or Supplements).</p>
<p><b>SOLVER_REASON_RESOLVE_ORPHAN</b></p>
<p>The decision about the package was made when deciding the fate of orphaned packages.</p>
<p><b>SOLVER_REASON_RECOMMENDED</b></p>
<p>This is a special case of SOLVER_REASON_WEAKDEP.</p>
<p><b>SOLVER_REASON_SUPPLEMENTED</b></p>
<p>This is a special case of SOLVER_REASON_WEAKDEP.</p>
<p><b>SOLVER_REASON_UNSOLVABLE</b></p>
<p>This is a special case where a rule cannot be fulfilled.</p>
<p><b>SOLVER_REASON_PREMISE</b></p>
<p>This is a special case for the premises of learnt rules.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                             /* read only */
<i>$job</i><b>-&gt;{pool}</b>
<i>d</i><b>.pool</b>
<i>d</i><b>.pool</b></pre> <p>Back pointer to pool.</p> <h3>METHODS</h3> <pre><b>int set_flag(int</b> <i>flag</i><b>, int</b> <i>value</i><b>)</b>
my <i>$oldvalue</i> <b>=</b> <i>$solver</i><b>-&gt;set_flag(</b><i>$flag</i><b>,</b> <i>$value</i><b>)</b>;
<i>oldvalue</i> <b>=</b> <i>solver</i><b>.set_flag(</b><i>flag</i><b>,</b> <i>value</i><b>)</b>
<i>oldvalue</i> <b>=</b> <i>solver</i><b>.set_flag(</b><i>flag</i><b>,</b> <i>value</i><b>)</b></pre>  <pre><b>int get_flag(int</b> <i>flag</i><b>)</b>
my <i>$value</i> <b>=</b> <i>$solver</i><b>-&gt;get_flag(</b><i>$flag</i><b>)</b>;
<i>value</i> <b>=</b> <i>solver</i><b>.get_flag(</b><i>flag</i><b>)</b>
<i>value</i> <b>=</b> <i>solver</i><b>.get_flag(</b><i>flag</i><b>)</b></pre> <p>Set/get a solver specific flag. The flags define the policies the solver has to obey. The flags are explained in the CONSTANTS section of this class.</p>
 <pre><b>Problem *solve(Job *</b><i>jobs</i><b>)</b>
my <i>@problems</i> <b>=</b> <i>$solver</i><b>-&gt;solve(\</b><i>@jobs</i><b>)</b>;
<i>problems</i> <b>=</b> <i>solver</i><b>.solve(</b><i>jobs</i><b>)</b>
<i>problems</i> <b>=</b> <i>solver</i><b>.solve(</b><i>jobs</i><b>)</b></pre> <p>Solve a problem specified in the job list (plus the jobs defined in the pool). Returns an array of problems that need user interaction, or an empty array if no problems were encountered. See the Problem class on how to deal with problems.</p>
 <pre><b>Transaction transaction()</b>
my <i>$trans</i> <b>=</b> <i>$solver</i><b>-&gt;transaction()</b>;
<i>trans</i> <b>=</b> <i>solver</i><b>.transaction()</b>
<i>trans</i> <b>=</b> <i>solver</i><b>.transaction()</b></pre> <p>Return the transaction to implement the calculated package changes. A transaction is available even if problems were found, this is useful for interactive user interfaces that show both the job result and the problems.</p>
 <pre><b>Solvable *get_recommended(bool</b> <i>noselected</i><b>=0)</b>
my <i>@solvables</i> <b>=</b> <i>$solver</i><b>-&gt;get_recommended()</b>;
<i>solvables</i> <b>=</b> <i>solver</i><b>.get_recommended()</b>
<i>solvables</i> <b>=</b> <i>solver</i><b>.get_recommended()</b></pre> <p>Return all solvables that are recommended by the solver run result. This includes solvables included in the result; set noselected if you want to filter those.</p>
 <pre><b>Solvable *get_suggested(bool</b> <i>noselected</i><b>=0)</b>
my <i>@solvables</i> <b>=</b> <i>$solver</i><b>-&gt;get_suggested()</b>;
<i>solvables</i> <b>=</b> <i>solver</i><b>.get_suggested()</b>
<i>solvables</i> <b>=</b> <i>solver</i><b>.get_suggested()</b></pre> <p>Return all solvables that are suggested by the solver run result. This includes solvables included in the result; set noselected if you want to filter those.</p>
 <pre><i>Decision</i> <b>= get_decision(Solvable *</b><i>s</i><b>)</b>
my <i>$decision</i> <b>=</b> <i>$solver</i><b>-&gt;get_decision(</b><i>$solvable</i><b>)</b>;
<i>decision</i> <b>=</b> <i>solver</i><b>.get_decision(</b><i>solvable</i><b>)</b>;
<i>decision</i> <b>=</b> <i>solver</i><b>.get_decision(</b><i>solvable</i><b>)</b>;</pre> <p>Return a decision object that describes why a specific solvable was installed or erased. See the Decision class for more information.</p>
 <pre><b>Decision *get_decisionlist(Solvable *</b><i>s</i><b>)</b>
my <i>@decisions</i> <b>=</b> <i>$solver</i><b>-&gt;get_decisionlist(</b><i>$solvable</i><b>)</b>;
<i>decisions</i> <b>=</b> <i>solver</i><b>.get_decisionlist(</b><i>solvable</i><b>)</b>
<i>decisions</i> <b>=</b> <i>solver</i><b>.get_decisionlist(</b><i>solvable</i><b>)</b></pre> <p>Return a list of decisions that caused the specific solvable to be installed or erased. This is usually more useful than the get_decision() method, as it returns every involved decision instead of just a single one.</p>
 <pre><b>Alternative *alternatives()</b>
my <i>@alternatives</i> <b>=</b> <i>$solver</i><b>-&gt;alternatives()</b>;
<i>alternatives</i> <b>=</b> <i>solver</i><b>.alternatives()</b>
<i>alternatives</i> <b>=</b> <i>solver</i><b>.alternatives()</b></pre> <p>Return all alternatives recorded in the solver run. See the Alternative class for more information.</p>
 <pre><b>int alternatives_count()</b>
my <i>$cnt</i> <b>=</b> <i>$solver</i><b>-&gt;alternatives_count()</b>;
<i>cnt</i> <b>=</b> <i>solver</i><b>.alternatives_count()</b>
<i>cnt</i> <b>=</b> <i>solver</i><b>.alternatives_count()</b></pre> <p>Return the number of alternatives without creating alternative objects.</p> <h2>THE PROBLEM CLASS</h2>
<p>Problems are the way of the solver to interact with the user. You can simply list all problems and terminate your program, but a better way is to present solutions to the user and let him pick the ones he likes.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                           /* read only */
<i>$problem</i><b>-&gt;{solv}</b>
<i>problem</i><b>.solv</b>
<i>problem</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id id;</b>                                  /* read only */
<i>$problem</i><b>-&gt;{id}</b>
<i>problem</i><b>.id</b>
<i>problem</i><b>.id</b></pre> <p>Id of the problem. The first problem has Id 1, they are numbered consecutively.</p> <h3>METHODS</h3> <pre><b>Rule findproblemrule()</b>
my <i>$probrule</i> <b>=</b> <i>$problem</i><b>-&gt;findproblemrule()</b>;
<i>probrule</i> <b>=</b> <i>problem</i><b>.findproblemrule()</b>
<i>probrule</i> <b>=</b> <i>problem</i><b>.findproblemrule()</b></pre> <p>Return the rule that caused the problem. Of course in most situations there is no single responsible rule, but many rules that interconnect with each created the problem. Nevertheless, the solver uses some heuristic approach to find a rule that somewhat describes the problem best to the user.</p>
 <pre><b>Rule *findallproblemrules(bool</b> <i>unfiltered</i> <b>= 0)</b>
my <i>@probrules</i> <b>=</b> <i>$problem</i><b>-&gt;findallproblemrules()</b>;
<i>probrules</i> <b>=</b> <i>problem</i><b>.findallproblemrules()</b>
<i>probrules</i> <b>=</b> <i>problem</i><b>.findallproblemrules()</b></pre> <p>Return all rules responsible for the problem. The returned set of rules contains all the needed information why there was a problem, but it’s hard to present them to the user in a sensible way. The default is to filter out all update and job rules (unless the returned rules only consist of those types).</p>
 <pre><b>Decision *get_decisionlist()</b>
my <i>@decisions</i> <b>=</b> <i>$problem</i><b>-&gt;get_decisionlist()</b>;
<i>decisions</i> <b>=</b> <i>problem</i><b>.get_decisionlist()</b>
<i>decisions</i> <b>=</b> <i>problem</i><b>.get_decisionlist()</b></pre> <p>Return a list of decisions proving the problem. This is somewhat similar to the findallproblemrules(), but the output is in an order that makes it easier to understand why the solver could not find a solution.</p>
 <pre><b>Decisionset *get_decisionsetlist()</b>
my <i>@decisionsets</i> <b>=</b> <i>$problem</i><b>-&gt;get_decisionsetlist()</b>;
<i>decisionsets</i> <b>=</b> <i>problem</i><b>.get_decisionsetlist()</b>
<i>decisionsets</i> <b>=</b> <i>problem</i><b>.get_decisionsetlist()</b></pre> <p>Like the get_decisionlist() method, but the decisions are merged into individual sets.</p>
 <pre><b>Rule *get_learnt()</b>
my <i>@learnt</i> <b>=</b> <i>$problem</i><b>-&gt;get_learnt()</b>;
<i>learnt</i> <b>=</b> <i>problem</i><b>.get_learnt()</b>
<i>learnt</i> <b>=</b> <i>problem</i><b>.get_lerant()</b></pre> <p>Return a list of learnt rules that are part of the problem proof. This is useful for presenting a complete proof to the user.</p>
 <pre><b>Solution *solutions()</b>
my <i>@solutions</i> <b>=</b> <i>$problem</i><b>-&gt;solutions()</b>;
<i>solutions</i> <b>=</b> <i>problem</i><b>.solutions()</b>
<i>solutions</i> <b>=</b> <i>problem</i><b>.solutions()</b></pre> <p>Return an array containing multiple possible solutions to fix the problem. See the solution class for more information.</p>
 <pre><b>int solution_count()</b>
my <i>$cnt</i> <b>=</b> <i>$problem</i><b>-&gt;solution_count()</b>;
<i>cnt</i> <b>=</b> <i>problem</i><b>.solution_count()</b>
<i>cnt</i> <b>=</b> <i>problem</i><b>.solution_count()</b></pre> <p>Return the number of solutions without creating solution objects.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$problem</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>problem</i><b>)</b>
<i>str</i> <b>=</b> <i>problem</i><b>.to_s</b></pre> <p>Return a string describing the problem. This is a convenience function, it is a shorthand for calling findproblemrule(), then ruleinfo() on the problem rule and problemstr() on the ruleinfo object.</p> <h2>THE RULE CLASS</h2>
<p>Rules are the basic block of sat solving. Each package dependency gets translated into one or multiple rules.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                           /* read only */
<i>$rule</i><b>-&gt;{solv}</b>
<i>rule</i><b>.solv</b>
<i>rule</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id id;</b>                                  /* read only */
<i>$rule</i><b>-&gt;{id}</b>
<i>rule</i><b>.id</b>
<i>rule</i><b>.id</b></pre> <p>The id of the rule.</p>
 <pre><b>int type;</b>                               /* read only */
<i>$rule</i><b>-&gt;{type}</b>
<i>rule</i><b>.type</b>
<i>rule</i><b>.type</b></pre> <p>The basic type of the rule. See the constant section of the solver class for the type list.</p> <h3>METHODS</h3> <pre><b>Ruleinfo info()</b>
my <i>$ruleinfo</i> <b>=</b> <i>$rule</i><b>-&gt;info()</b>;
<i>ruleinfo</i> <b>=</b> <i>rule</i><b>.info()</b>
<i>ruleinfo</i> <b>=</b> <i>rule</i><b>.info()</b></pre> <p>Return a Ruleinfo object that contains information about why the rule was created. But see the allinfos() method below.</p>
 <pre><b>Ruleinfo *allinfos()</b>
my <i>@ruleinfos</i> <b>=</b> <i>$rule</i><b>-&gt;allinfos()</b>;
<i>ruleinfos</i> <b>=</b> <i>rule</i><b>.allinfos()</b>
<i>ruleinfos</i> <b>=</b> <i>rule</i><b>.allinfos()</b></pre> <p>As the same dependency rule can get created because of multiple dependencies, one Ruleinfo is not enough to describe the reason. Thus the allinfos() method returns an array of all infos about a rule.</p>
 <pre><b>Decision *get_decisionlist()</b>
my <i>@decisions</i> <b>=</b> <i>$rule</i><b>-&gt;get_decisionlist()</b>;
<i>decisions</i> <b>=</b> <i>rule</i><b>.get_decisionlist()</b>
<i>decisions</i> <b>=</b> <i>rule</i><b>.get_decisionlist()</b></pre> <p>Return a list of decisions proving a learnt rule.</p>
 <pre><b>Decision *get_decisionsetlist()</b>
my <i>@decisionsets</i> <b>=</b> <i>$rule</i><b>-&gt;get_decisionsetlist()</b>;
<i>decisionsets</i> <b>=</b> <i>rule</i><b>.get_decisionsetlist()</b>
<i>decisionsets</i> <b>=</b> <i>rule</i><b>.get_decisionsetlist()</b></pre> <p>Like the get_decisionlist() method, but the decisions are merged into individual sets.</p>
 <pre><b>Rule *get_learnt()</b>
my <i>@learnt</i> <b>=</b> <i>$rule</i><b>-&gt;get_learnt()</b>;
<i>learnt</i> <b>=</b> <i>rule</i><b>.get_learnt()</b>
<i>learnt</i> <b>=</b> <i>rule</i><b>.get_lerant()</b></pre> <p>Return a list of learnt rules that are part of the learnt rule proof.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$rule1</i> <b>==</b> <i>$rule2</i><b>)</b>
<b>if</b> <i>rule1</i> <b>==</b> <i>rule2</i><b>:</b>
<b>if</b> <i>rule1</i> <b>==</b> <i>rule2</i></pre> <p>Two rules are equal if they belong to the same solver and have the same id.</p> <h2>THE RULEINFO CLASS</h2>
<p>A Ruleinfo describes one reason why a rule was created.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                           /* read only */
<i>$ruleinfo</i><b>-&gt;{solv}</b>
<i>ruleinfo</i><b>.solv</b>
<i>ruleinfo</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>int type;</b>                               /* read only */
<i>$ruleinfo</i><b>-&gt;{type}</b>
<i>ruleinfo</i><b>.type</b>
<i>ruleinfo</i><b>.type</b></pre> <p>The type of the ruleinfo. See the constant section of the solver class for the rule type list and the special type list.</p>
 <pre><b>Dep *dep;</b>                               /* read only */
<i>$ruleinfo</i><b>-&gt;{dep}</b>
<i>ruleinfo</i><b>.dep</b>
<i>ruleinfo</i><b>.dep</b></pre> <p>The dependency leading to the creation of the rule.</p>
 <pre><b>Dep *dep_id;</b>                            /* read only */
<i>$ruleinfo</i><b>-&gt;{</b><i>dep_id</i><b>}</b>
<i>ruleinfo</i><b>.dep_id</b>
<i>ruleinfo</i><b>.dep_id</b></pre> <p>The Id of the dependency leading to the creation of the rule, or zero.</p>
 <pre><b>Solvable *solvable;</b>                     /* read only */
<i>$ruleinfo</i><b>-&gt;{solvable}</b>
<i>ruleinfo</i><b>.solvable</b>
<i>ruleinfo</i><b>.solvable</b></pre> <p>The involved Solvable, e.g. the one containing the dependency.</p>
 <pre><b>Solvable *othersolvable;</b>                /* read only */
<i>$ruleinfo</i><b>-&gt;{othersolvable}</b>
<i>ruleinfo</i><b>.othersolvable</b>
<i>ruleinfo</i><b>.othersolvable</b></pre> <p>The other involved Solvable (if any), e.g. the one providing the dependency.</p>
 <pre><b>const char *problemstr()</b>;
my <i>$str</i> <b>=</b> <i>$ruleinfo</i><b>-&gt;problemstr()</b>;
<i>str</i> <b>=</b> <i>ruleinfo</i><b>.problemstr()</b>
<i>str</i> <b>=</b> <i>ruleinfo</i><b>.problemstr()</b></pre> <p>A string describing the ruleinfo from a problem perspective. This probably only makes sense if the rule is part of a problem.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$ruleinfo</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>ruleinfo</i><b>)</b>
<i>str</i> <b>=</b> <i>ruleinfo</i><b>.to_s</b></pre> <p>A string describing the ruleinfo, i.e. the reason why the corresponding rule has been created.</p> <h2>THE SOLUTION CLASS</h2>
<p>A solution solves one specific problem. It consists of multiple solution elements that all need to be executed.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                           /* read only */
<i>$solution</i><b>-&gt;{solv}</b>
<i>solution</i><b>.solv</b>
<i>solution</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id problemid;</b>                           /* read only */
<i>$solution</i><b>-&gt;{problemid}</b>
<i>solution</i><b>.problemid</b>
<i>solution</i><b>.problemid</b></pre> <p>Id of the problem the solution solves.</p>
 <pre><b>Id id;</b>                                  /* read only */
<i>$solution</i><b>-&gt;{id}</b>
<i>solution</i><b>.id</b>
<i>solution</i><b>.id</b></pre> <p>Id of the solution. The first solution has Id 1, they are numbered consecutively.</p> <h3>METHODS</h3> <pre><b>Solutionelement *elements(bool</b> <i>expandreplaces</i> <b>= 0)</b>
my <i>@solutionelements</i> <b>=</b> <i>$solution</i><b>-&gt;elements()</b>;
<i>solutionelements</i> <b>=</b> <i>solution</i><b>.elements()</b>
<i>solutionelements</i> <b>=</b> <i>solution</i><b>.elements()</b></pre> <p>Return an array containing the elements describing what needs to be done to implement the specific solution. If expandreplaces is true, elements of type SOLVER_SOLUTION_REPLACE will be replaced by one or more elements replace elements describing the policy mismatches.</p>
 <pre><b>int element_count()</b>
my <i>$cnt</i> <b>=</b> <i>$solution</i><b>-&gt;solution_count()</b>;
<i>cnt</i> <b>=</b> <i>solution</i><b>.element_count()</b>
<i>cnt</i> <b>=</b> <i>solution</i><b>.element_count()</b></pre> <p>Return the number of solution elements without creating objects. Note that the count does not match the number of objects returned by the elements() method of expandreplaces is set to true.</p> <h2>THE SOLUTIONELEMENT CLASS</h2>
<p>A solution element describes a single action of a solution. The action is always either to remove one specific job or to add a new job that installs or erases a single specific package.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                           /* read only */
<i>$solutionelement</i><b>-&gt;{solv}</b>
<i>solutionelement</i><b>.solv</b>
<i>solutionelement</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id problemid;</b>                           /* read only */
<i>$solutionelement</i><b>-&gt;{problemid}</b>
<i>solutionelement</i><b>.problemid</b>
<i>solutionelement</i><b>.problemid</b></pre> <p>Id of the problem the element (partly) solves.</p>
 <pre><b>Id solutionid;</b>                          /* read only */
<i>$solutionelement</i><b>-&gt;{solutionid}</b>
<i>solutionelement</i><b>.solutionid</b>
<i>solutionelement</i><b>.solutionid</b></pre> <p>Id of the solution the element is a part of.</p>
 <pre><b>Id id;</b>                                  /* read only */
<i>$solutionelement</i><b>-&gt;{id}</b>
<i>solutionelement</i><b>.id</b>
<i>solutionelement</i><b>.id</b></pre> <p>Id of the solution element. The first element has Id 1, they are numbered consecutively.</p>
 <pre><b>Id type;</b>                                /* read only */
<i>$solutionelement</i><b>-&gt;{type}</b>
<i>solutionelement</i><b>.type</b>
<i>solutionelement</i><b>.type</b></pre> <p>Type of the solution element. See the constant section of the solver class for the existing types.</p>
 <pre><b>Solvable *solvable;</b>                     /* read only */
<i>$solutionelement</i><b>-&gt;{solvable}</b>
<i>solutionelement</i><b>.solvable</b>
<i>solutionelement</i><b>.solvable</b></pre> <p>The installed solvable that needs to be replaced for replacement elements.</p>
 <pre><b>Solvable *replacement;</b>                  /* read only */
<i>$solutionelement</i><b>-&gt;{replacement}</b>
<i>solutionelement</i><b>.replacement</b>
<i>solutionelement</i><b>.replacement</b></pre> <p>The solvable that needs to be installed to fix the problem.</p>
 <pre><b>int jobidx;</b>                             /* read only */
<i>$solutionelement</i><b>-&gt;{jobidx}</b>
<i>solutionelement</i><b>.jobidx</b>
<i>solutionelement</i><b>.jobidx</b></pre> <p>The index of the job that needs to be removed to fix the problem, or -1 if the element is of another type. Note that it’s better to change the job to SOLVER_NOOP type so that the numbering of other elements does not get disturbed. This method works both for types SOLVER_SOLUTION_JOB and SOLVER_SOLUTION_POOLJOB.</p> <h3>METHODS</h3> <pre><b>Solutionelement *replaceelements()</b>
my <i>@solutionelements</i> <b>=</b> <i>$solutionelement</i><b>-&gt;replaceelements()</b>;
<i>solutionelements</i> <b>=</b> <i>solutionelement</i><b>.replaceelements()</b>
<i>solutionelements</i> <b>=</b> <i>solutionelement</i><b>.replaceelements()</b></pre> <p>If the solution element is of type SOLVER_SOLUTION_REPLACE, return an array of elements describing the policy mismatches, otherwise return a copy of the element. See also the “expandreplaces” option in the solution’s elements() method.</p>
 <pre><b>int illegalreplace()</b>
my <i>$illegal</i> <b>=</b> <i>$solutionelement</i><b>-&gt;illegalreplace()</b>;
<i>illegal</i> <b>=</b> <i>solutionelement</i><b>.illegalreplace()</b>
<i>illegal</i> <b>=</b> <i>solutionelement</i><b>.illegalreplace()</b></pre> <p>Return an integer that contains the policy mismatch bits or-ed together, or zero if there was no policy mismatch. See the policy error constants in the solver class.</p>
 <pre><b>Job Job()</b>
my <i>$job</i> <b>=</b> <i>$solutionelement</i><b>-&gt;Job()</b>;
<i>illegal</i> <b>=</b> <i>solutionelement</i><b>.Job()</b>
<i>illegal</i> <b>=</b> <i>solutionelement</i><b>.Job()</b></pre> <p>Create a job that implements the solution element. Add this job to the array of jobs for all elements of type different to SOLVER_SOLUTION_JOB and SOLVER_SOLUTION_POOLJOB. For the latter two, a SOLVER_NOOB Job is created, you should replace the old job with the new one.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$solutionelement</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>solutionelement</i><b>)</b>
<i>str</i> <b>=</b> <i>solutionelement</i><b>.to_s</b></pre> <p>A string describing the change the solution element consists of.</p> <h2>THE TRANSACTION CLASS</h2>
<p>Transactions describe the output of a solver run. A transaction contains a number of transaction elements, each either the installation of a new package or the removal of an already installed package. The Transaction class supports a classify() method that puts the elements into different groups so that a transaction can be presented to the user in a meaningful way.</p> <h3>CONSTANTS</h3>
<p>Transaction element types, both active and passive</p>
<p><b>SOLVER_TRANSACTION_IGNORE</b></p>
<p>This element does nothing. Used to map element types that do not match the view mode.</p>
<p><b>SOLVER_TRANSACTION_INSTALL</b></p>
<p>This element installs a package.</p>
<p><b>SOLVER_TRANSACTION_ERASE</b></p>
<p>This element erases a package.</p>
<p><b>SOLVER_TRANSACTION_MULTIINSTALL</b></p>
<p>This element installs a package with a different version keeping the other versions installed.</p>
<p><b>SOLVER_TRANSACTION_MULTIREINSTALL</b></p>
<p>This element reinstalls an installed package keeping the other versions installed.</p>
<p>Transaction element types, active view</p>
<p><b>SOLVER_TRANSACTION_REINSTALL</b></p>
<p>This element re-installs a package, i.e. installs the same package again.</p>
<p><b>SOLVER_TRANSACTION_CHANGE</b></p>
<p>This element installs a package with same name, version, architecture but different content.</p>
<p><b>SOLVER_TRANSACTION_UPGRADE</b></p>
<p>This element installs a newer version of an installed package.</p>
<p><b>SOLVER_TRANSACTION_DOWNGRADE</b></p>
<p>This element installs an older version of an installed package.</p>
<p><b>SOLVER_TRANSACTION_OBSOLETES</b></p>
<p>This element installs a package that obsoletes an installed package.</p>
<p>Transaction element types, passive view</p>
<p><b>SOLVER_TRANSACTION_REINSTALLED</b></p>
<p>This element re-installs a package, i.e. installs the same package again.</p>
<p><b>SOLVER_TRANSACTION_CHANGED</b></p>
<p>This element replaces an installed package with one of the same name, version, architecture but different content.</p>
<p><b>SOLVER_TRANSACTION_UPGRADED</b></p>
<p>This element replaces an installed package with a new version.</p>
<p><b>SOLVER_TRANSACTION_DOWNGRADED</b></p>
<p>This element replaces an installed package with an old version.</p>
<p><b>SOLVER_TRANSACTION_OBSOLETED</b></p>
<p>This element replaces an installed package with a package that obsoletes it.</p>
<p>Pseudo element types for showing extra information used by classify()</p>
<p><b>SOLVER_TRANSACTION_ARCHCHANGE</b></p>
<p>This element replaces an installed package with a package of a different architecture.</p>
<p><b>SOLVER_TRANSACTION_VENDORCHANGE</b></p>
<p>This element replaces an installed package with a package of a different vendor.</p>
<p>Transaction mode flags</p>
<p><b>SOLVER_TRANSACTION_SHOW_ACTIVE</b></p>
<p>Filter for active view types. The default is to return passive view type, i.e. to show how the installed packages get changed.</p>
<p><b>SOLVER_TRANSACTION_SHOW_OBSOLETES</b></p>
<p>Do not map the obsolete view type into INSTALL/ERASE elements.</p>
<p><b>SOLVER_TRANSACTION_SHOW_ALL</b></p>
<p>If multiple packages replace an installed package, only the best of them is kept as OBSOLETE element, the other ones are mapped to INSTALL/ERASE elements. This is because most applications want to show just one package replacing the installed one. The SOLVER_TRANSACTION_SHOW_ALL makes the library keep all OBSOLETE elements.</p>
<p><b>SOLVER_TRANSACTION_SHOW_MULTIINSTALL</b></p>
<p>The library maps MULTIINSTALL elements to simple INSTALL elements. This flag can be used to disable the mapping.</p>
<p><b>SOLVER_TRANSACTION_CHANGE_IS_REINSTALL</b></p>
<p>Use this flag if you want to map CHANGE elements to the REINSTALL type.</p>
<p><b>SOLVER_TRANSACTION_OBSOLETE_IS_UPGRADE</b></p>
<p>Use this flag if you want to map OBSOLETE elements to the UPGRADE type.</p>
<p><b>SOLVER_TRANSACTION_MERGE_ARCHCHANGES</b></p>
<p>Do not add extra categories for every architecture change, instead cumulate them in one category.</p>
<p><b>SOLVER_TRANSACTION_MERGE_VENDORCHANGES</b></p>
<p>Do not add extra categories for every vendor change, instead cumulate them in one category.</p>
<p><b>SOLVER_TRANSACTION_RPM_ONLY</b></p>
<p>Special view mode that just returns IGNORE, ERASE, INSTALL, MULTIINSTALL elements. Useful if you want to find out what to feed to the underlying package manager.</p>
<p>Transaction order flags</p>
<p><b>SOLVER_TRANSACTION_KEEP_ORDERDATA</b></p>
<p>Do not throw away the dependency graph used for ordering the transaction. This flag is needed if you want to do manual ordering.</p> <h3>ATTRIBUTES</h3> <pre><b>Pool *pool;</b>                             /* read only */
<i>$trans</i><b>-&gt;{pool}</b>
<i>trans</i><b>.pool</b>
<i>trans</i><b>.pool</b></pre> <p>Back pointer to pool.</p> <h3>METHODS</h3> <pre><b>bool isempty()</b>
<i>$trans</i><b>-&gt;isempty()</b>
<i>trans</i><b>.isempty()</b>
<i>trans</i><b>.isempty?</b></pre> <p>Returns true if the transaction does not do anything, i.e. has no elements.</p>
 <pre><b>Solvable *newsolvables()</b>
my <i>@newsolvables</i> <b>=</b> <i>$trans</i><b>-&gt;newsolvables()</b>;
<i>newsolvables</i> <b>=</b> <i>trans</i><b>.newsolvables()</b>
<i>newsolvables</i> <b>=</b> <i>trans</i><b>.newsolvables()</b></pre> <p>Return all packages that are to be installed by the transaction. These are the packages that need to be downloaded from the repositories.</p>
 <pre><b>Solvable *keptsolvables()</b>
my <i>@keptsolvables</i> <b>=</b> <i>$trans</i><b>-&gt;keptsolvables()</b>;
<i>keptsolvables</i> <b>=</b> <i>trans</i><b>.keptsolvables()</b>
<i>keptsolvables</i> <b>=</b> <i>trans</i><b>.keptsolvables()</b></pre> <p>Return all installed packages that the transaction will keep installed.</p>
 <pre><b>Solvable *steps()</b>
my <i>@steps</i> <b>=</b> <i>$trans</i><b>-&gt;steps()</b>;
<i>steps</i> <b>=</b> <i>trans</i><b>.steps()</b>
<i>steps</i> <b>=</b> <i>trans</i><b>.steps()</b></pre> <p>Return all solvables that need to be installed (if the returned solvable is not already installed) or erased (if the returned solvable is installed). A step is also called a transaction element.</p>
 <pre><b>int steptype(Solvable *</b><i>solvable</i><b>, int</b> <i>mode</i><b>)</b>
my <i>$type</i> <b>=</b> <i>$trans</i><b>-&gt;steptype(</b><i>$solvable</i><b>,</b> <i>$mode</i><b>)</b>;
<i>type</i> <b>=</b> <i>trans</i><b>.steptype(</b><i>solvable</i><b>,</b> <i>mode</i><b>)</b>
<i>type</i> <b>=</b> <i>trans</i><b>.steptype(</b><i>solvable</i><b>,</b> <i>mode</i><b>)</b></pre> <p>Return the transaction type of the specified solvable. See the CONSTANTS sections for the mode argument flags and the list of returned types.</p>
 <pre><b>TransactionClass *classify(int</b> <i>mode</i> <b>= 0)</b>
my <i>@classes</i> <b>=</b> <i>$trans</i><b>-&gt;classify()</b>;
<i>classes</i> <b>=</b> <i>trans</i><b>.classify()</b>
<i>classes</i> <b>=</b> <i>trans</i><b>.classify()</b></pre> <p>Group the transaction elements into classes so that they can be displayed in a structured way. You can use various mapping mode flags to tweak the result to match your preferences, see the mode argument flag in the CONSTANTS section. See the TransactionClass class for how to deal with the returned objects.</p>
 <pre><b>Solvable othersolvable(Solvable *</b><i>solvable</i><b>)</b>
my <i>$other</i> <b>=</b> <i>$trans</i><b>-&gt;othersolvable(</b><i>$solvable</i><b>)</b>;
<i>other</i> <b>=</b> <i>trans</i><b>.othersolvable(</b><i>solvable</i><b>)</b>
<i>other</i> <b>=</b> <i>trans</i><b>.othersolvable(</b><i>solvable</i><b>)</b></pre> <p>Return the “other” solvable for a given solvable. For installed packages the other solvable is the best package with the same name that replaces the installed package, or the best package of the obsoleting packages if the package does not get replaced by one with the same name.</p>
<p>For to be installed packages, the “other” solvable is the best installed package with the same name that will be replaced, or the best packages of all the packages that are obsoleted if the new package does not replace a package with the same name.</p>
<p>Thus, the “other” solvable is normally the package that is also shown for a given package.</p>
 <pre><b>Solvable *allothersolvables(Solvable *</b><i>solvable</i><b>)</b>
my <i>@others</i> <b>=</b> <i>$trans</i><b>-&gt;allothersolvables(</b><i>$solvable</i><b>)</b>;
<i>others</i> <b>=</b> <i>trans</i><b>.allothersolvables(</b><i>solvable</i><b>)</b>
<i>others</i> <b>=</b> <i>trans</i><b>.allothersolvables(</b><i>solvable</i><b>)</b></pre> <p>For installed packages, returns all of the packages that replace us. For to be installed packages, returns all of the packages that the new package replaces. The special “other” solvable is always the first entry of the returned array.</p>
 <pre><b>long long calc_installsizechange()</b>
my <i>$change</i> <b>=</b> <i>$trans</i><b>-&gt;calc_installsizechange()</b>;
<i>change</i> <b>=</b> <i>trans</i><b>.calc_installsizechange()</b>
<i>change</i> <b>=</b> <i>trans</i><b>.calc_installsizechange()</b></pre> <p>Return the size change of the installed system in kilobytes (kibibytes).</p>
 <pre><b>void order(int</b> <i>flags</i> <b>= 0)</b>
<i>$trans</i><b>-&gt;order()</b>;
<i>trans</i><b>.order()</b>
<i>trans</i><b>.order()</b></pre> <p>Order the steps in the transactions so that dependent packages are updated before packages that depend on them. For rpm, you can also use rpmlib’s ordering functionality, debian’s dpkg does not provide a way to order a transaction.</p> <h3>ACTIVE/PASSIVE VIEW</h3>
<p>Active view lists what new packages get installed, while passive view shows what happens to the installed packages. Most often there’s not much difference between the two modes, but things get interesting if multiple packages get replaced by one new package. Say you have installed packages A-1-1 and B-1-1, and now install A-2-1 which has a new dependency that obsoletes B. The transaction elements will be</p>
 <pre>updated   A-1-1 (other: A-2-1)
obsoleted B-1-1 (other: A-2-1)</pre> <p>in passive mode, but</p>
 <pre>update A-2-1 (other: A-1-1)
erase  B</pre> <p>in active mode. If the mode contains SOLVER_TRANSACTION_SHOW_ALL, the passive mode list will be unchanged but the active mode list will just contain A-2-1.</p> <h2>THE TRANSACTIONCLASS CLASS</h2>
<p>Objects of this type are returned by the classify() Transaction method.</p> <h3>ATTRIBUTES</h3> <pre><b>Transaction *transaction;</b>               /* read only */
<i>$class</i><b>-&gt;{transaction}</b>
<i>class</i><b>.transaction</b>
<i>class</i><b>.transaction</b></pre> <p>Back pointer to transaction object.</p>
 <pre><b>int type;</b>                               /* read only */
<i>$class</i><b>-&gt;{type}</b>
<i>class</i><b>.type</b>
<i>class</i><b>.type</b></pre> <p>The type of the transaction elements in the class.</p>
 <pre><b>int count;</b>                              /* read only */
<i>$class</i><b>-&gt;{count}</b>
<i>class</i><b>.count</b>
<i>class</i><b>.count</b></pre> <p>The number of elements in the class.</p>
 <pre><b>const char *</b><i>fromstr</i>;
<i>$class</i><b>-&gt;{fromstr}</b>
<i>class</i><b>.fromstr</b>
<i>class</i><b>.fromstr</b></pre> <p>The old vendor or architecture.</p>
 <pre><b>const char *</b><i>tostr</i>;
<i>$class</i><b>-&gt;{tostr}</b>
<i>class</i><b>.tostr</b>
<i>class</i><b>.tostr</b></pre> <p>The new vendor or architecture.</p>
 <pre><b>Id</b> <i>fromid</i>;
<i>$class</i><b>-&gt;{fromid}</b>
<i>class</i><b>.fromid</b>
<i>class</i><b>.fromid</b></pre> <p>The id of the old vendor or architecture.</p>
 <pre><b>Id</b> <i>toid</i>;
<i>$class</i><b>-&gt;{toid}</b>
<i>class</i><b>.toid</b>
<i>class</i><b>.toid</b></pre> <p>The id of the new vendor or architecture.</p> <h3>METHODS</h3> <pre><b>void solvables()</b>;
my <i>@solvables</i> <b>=</b> <i>$class</i><b>-&gt;solvables()</b>;
<i>solvables</i> <b>=</b> <i>class</i><b>.solvables()</b>
<i>solvables</i> <b>=</b> <i>class</i><b>.solvables()</b></pre> <p>Return the solvables for all transaction elements in the class.</p> <h2>CHECKSUMS</h2>
<p>Checksums (also called hashes) are used to make sure that downloaded data is not corrupt and also as a fingerprint mechanism to check if data has changed.</p> <h3>CLASS METHODS</h3> <pre><b>Chksum Chksum(Id</b> <i>type</i><b>)</b>
my <i>$chksum</i> <b>= solv::Chksum-&gt;new(</b><i>$type</i><b>)</b>;
<i>chksum</i> <b>= solv.Chksum(</b><i>type</i><b>)</b>
<i>chksum</i> <b>= Solv::Chksum.new(</b><i>type</i><b>)</b></pre> <p>Create a checksum object. Currently the following types are supported:</p>
 <pre><b>REPOKEY_TYPE_MD5</b>
<b>REPOKEY_TYPE_SHA1</b>
<b>REPOKEY_TYPE_SHA224</b>
<b>REPOKEY_TYPE_SHA256</b>
<b>REPOKEY_TYPE_SHA384</b>
<b>REPOKEY_TYPE_SHA512</b></pre> <p>These keys are constants in the <b>solv</b> class.</p>
 <pre><b>Chksum Chksum(Id</b> <i>type</i><b>, const char *</b><i>hex</i><b>)</b>
my <i>$chksum</i> <b>= solv::Chksum-&gt;new(</b><i>$type</i><b>,</b> <i>$hex</i><b>)</b>;
<i>chksum</i> <b>= solv.Chksum(</b><i>type</i><b>,</b> <i>hex</i><b>)</b>
<i>chksum</i> <b>= Solv::Chksum.new(</b><i>type</i><b>,</b> <i>hex</i><b>)</b></pre> <p>Create an already finalized checksum object from a hex string.</p>
 <pre><b>Chksum Chksum_from_bin(Id</b> <i>type</i><b>, char *</b><i>bin</i><b>)</b>
my <i>$chksum</i> <b>= solv::Chksum-&gt;from_bin(</b><i>$type</i><b>,</b> <i>$bin</i><b>)</b>;
<i>chksum</i> <b>= solv.Chksum.from_bin(</b><i>type</i><b>,</b> <i>bin</i><b>)</b>
<i>chksum</i> <b>= Solv::Chksum.from_bin(</b><i>type</i><b>,</b> <i>bin</i><b>)</b></pre> <p>Create an already finalized checksum object from a binary checksum.</p> <h3>ATTRIBUTES</h3> <pre><b>Id type;</b>                        /* read only */
<i>$chksum</i><b>-&gt;{type}</b>
<i>chksum</i><b>.type</b>
<i>chksum</i><b>.type</b></pre> <p>Return the type of the checksum object.</p> <h3>METHODS</h3> <pre><b>void add(const char *</b><i>str</i><b>)</b>
<i>$chksum</i><b>-&gt;add(</b><i>$str</i><b>)</b>;
<i>chksum</i><b>.add(</b><i>str</i><b>)</b>
<i>chksum</i><b>.add(</b><i>str</i><b>)</b></pre> <p>Add a (binary) string to the checksum.</p>
 <pre><b>void add_fp(FILE *</b><i>fp</i><b>)</b>
<i>$chksum</i><b>-&gt;add_fp(</b><i>$file</i><b>)</b>;
<i>chksum</i><b>.add_fp(</b><i>file</i><b>)</b>
<i>chksum</i><b>.add_fp(</b><i>file</i><b>)</b></pre> <p>Add the contents of a file to the checksum.</p>
 <pre><b>void add_stat(const char *</b><i>filename</i><b>)</b>
<i>$chksum</i><b>-&gt;add_stat(</b><i>$filename</i><b>)</b>;
<i>chksum</i><b>.add_stat(</b><i>filename</i><b>)</b>
<i>chksum</i><b>.add_stat(</b><i>filename</i><b>)</b></pre> <p>Stat the file and add the dev/ino/size/mtime member to the checksum. If the stat fails, the members are zeroed.</p>
 <pre><b>void add_fstat(int</b> <i>fd</i><b>)</b>
<i>$chksum</i><b>-&gt;add_fstat(</b><i>$fd</i><b>)</b>;
<i>chksum</i><b>.add_fstat(</b><i>fd</i><b>)</b>
<i>chksum</i><b>.add_fstat(</b><i>fd</i><b>)</b></pre> <p>Same as add_stat, but instead of the filename a file descriptor is used.</p>
 <pre><b>unsigned char *raw()</b>
my <i>$raw</i> <b>=</b> <i>$chksum</i><b>-&gt;raw()</b>;
<i>raw</i> <b>=</b> <i>chksum</i><b>.raw()</b>
<i>raw</i> <b>=</b> <i>chksum</i><b>.raw()</b></pre> <p>Finalize the checksum and return the result as raw bytes. This means that the result can contain NUL bytes or unprintable characters.</p>
 <pre><b>const char *hex()</b>
my <i>$raw</i> <b>=</b> <i>$chksum</i><b>-&gt;hex()</b>;
<i>raw</i> <b>=</b> <i>chksum</i><b>.hex()</b>
<i>raw</i> <b>=</b> <i>chksum</i><b>.hex()</b></pre> <p>Finalize the checksum and return the result as hex string.</p>
 <pre><b>const char *typestr()</b>
my <i>$typestr</i> <b>=</b> <i>$chksum</i><b>-&gt;typestr()</b>;
<i>typestr</i> <b>=</b> <i>chksum</i><b>.typestr</b>
<i>typestr</i> <b>=</b> <i>chksum</i><b>.typestr</b></pre> <p>Return the type of the checksum as a string, e.g. &quot;sha256&quot;.</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$chksum1</i> <b>==</b> <i>$chksum2</i><b>)</b>
<b>if</b> <i>chksum1</i> <b>==</b> <i>chksum2</i><b>:</b>
<b>if</b> <i>chksum1</i> <b>==</b> <i>chksum2</i></pre> <p>Checksums are equal if they are of the same type and the finalized results are the same.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$chksum</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>chksum</i><b>)</b>
<i>str</i> <b>=</b> <i>chksum</i><b>.to_s</b></pre> <p>If the checksum is finished, the checksum is returned as &quot;&lt;type&gt;:&lt;hex&gt;&quot; string. Otherwise &quot;&lt;type&gt;:unfinished&quot; is returned.</p> <h2>FILE MANAGEMENT</h2>
<p>This functions were added because libsolv uses standard <b>FILE</b> pointers to read/write files, but languages like perl have their own implementation of files. The libsolv functions also support decompression and compression, the algorithm is selected by looking at the file name extension.</p>
 <pre><b>FILE *xfopen(char *</b><i>fn</i><b>, char *</b><i>mode</i> <b>= &quot;r&quot;)</b>
my <i>$file</i> <b>= solv::xfopen(</b><i>$path</i><b>)</b>;
<i>file</i> <b>= solv.xfopen(</b><i>path</i><b>)</b>
<i>file</i> <b>= Solv::xfopen(</b><i>path</i><b>)</b></pre> <p>Open a file at the specified path. The mode argument is passed on to the stdio library.</p>
 <pre><b>FILE *xfopen_fd(char *</b><i>fn</i><b>, int</b> <i>fileno</i><b>)</b>
my <i>$file</i> <b>= solv::xfopen_fd(</b><i>$path</i><b>,</b> <i>$fileno</i><b>)</b>;
<i>file</i> <b>= solv.xfopen_fd(</b><i>path</i><b>,</b> <i>fileno</i><b>)</b>
<i>file</i> <b>= Solv::xfopen_fd(</b><i>path</i><b>,</b> <i>fileno</i><b>)</b></pre> <p>Create a file handle from the specified file descriptor. The path argument is only used to select the correct (de-)compression algorithm, use an empty path if you want to make sure to read/write raw data. The file descriptor is dup()ed before the file handle is created.</p> <h3>METHODS</h3> <pre><b>int fileno()</b>
my <i>$fileno</i> <b>=</b> <i>$file</i><b>-&gt;fileno()</b>;
<i>fileno</i> <b>=</b> <i>file</i><b>.fileno()</b>
<i>fileno</i> <b>=</b> <i>file</i><b>.fileno()</b></pre> <p>Return file file descriptor of the file. If the file is not open, -1 is returned.</p>
 <pre><b>void cloexec(bool</b> <i>state</i><b>)</b>
<i>$file</i><b>-&gt;cloexec(</b><i>$state</i><b>)</b>;
<i>file</i><b>.cloexec(</b><i>state</i><b>)</b>
<i>file</i><b>.cloexec(</b><i>state</i><b>)</b></pre> <p>Set the close-on-exec flag of the file descriptor. The xfopen function returns files with close-on-exec turned on, so if you want to pass a file to some other process you need to call cloexec(0) before calling exec.</p>
 <pre><b>int dup()</b>
my <i>$fileno</i> <b>=</b> <i>$file</i><b>-&gt;dup()</b>;
<i>fileno</i> <b>=</b> <i>file</i><b>.dup()</b>
<i>fileno</i> <b>=</b> <i>file</i><b>.dup()</b></pre> <p>Return a copy of the descriptor of the file. If the file is not open, -1 is returned.</p>
 <pre><b>bool flush()</b>
<i>$file</i><b>-&gt;flush()</b>;
<i>file</i><b>.flush()</b>
<i>file</i><b>.flush()</b></pre> <p>Flush the file. Returns false if there was an error. Flushing a closed file always returns true.</p>
 <pre><b>bool close()</b>
<i>$file</i><b>-&gt;close()</b>;
<i>file</i><b>.close()</b>
<i>file</i><b>.close()</b></pre> <p>Close the file. This is needed for languages like Ruby that do not destruct objects right after they are no longer referenced. In that case, it is good style to close open files so that the file descriptors are freed right away. Returns false if there was an error.</p> <h2>THE REPODATA CLASS</h2>
<p>The Repodata stores attributes for packages and the repository itself, each repository can have multiple repodata areas. You normally only need to directly access them if you implement lazy downloading of repository data. Repodata areas are created by calling the repository’s add_repodata() method or by using repo_add methods without the REPO_REUSE_REPODATA or REPO_USE_LOADING flag.</p> <h3>ATTRIBUTES</h3> <pre><b>Repo *repo;</b>                     /* read only */
<i>$data</i><b>-&gt;{repo}</b>
<i>data</i><b>.repo</b>
<i>data</i><b>.repo</b></pre> <p>Back pointer to repository object.</p>
 <pre><b>Id id;</b>                                  /* read only */
<i>$data</i><b>-&gt;{id}</b>
<i>data</i><b>.id</b>
<i>data</i><b>.id</b></pre> <p>The id of the repodata area. Repodata ids of different repositories overlap.</p> <h3>METHODS</h3> <pre><b>internalize()</b>
<i>$data</i><b>-&gt;internalize()</b>;
<i>data</i><b>.internalize()</b>
<i>data</i><b>.internalize()</b></pre> <p>Internalize newly added data. The lookup functions will only see the new data after it has been internalized.</p>
 <pre><b>bool write(FILE *</b><i>fp</i><b>)</b>
<i>$data</i><b>-&gt;write(</b><i>$fp</i><b>)</b>;
<i>data</i><b>.write(</b><i>fp</i><b>)</b>
<i>data</i><b>.write(</b><i>fp</i><b>)</b></pre> <p>Write the contents of the repodata area as solv file.</p>
 <pre><b>Id str2dir(const char *</b><i>dir</i><b>, bool</b> <i>create</i> <b>= 1)</b>
my <i>$did</i> <b>=</b> <i>data</i><b>-&gt;str2dir(</b><i>$dir</i><b>)</b>;
<i>did</i> <b>=</b> <i>data</i><b>.str2dir(</b><i>dir</i><b>)</b>
<i>did</i> <b>=</b> <i>data</i><b>.str2dir(</b><i>dir</i><b>)</b></pre>  <pre><b>const char *dir2str(Id</b> <i>did</i><b>, const char *</b><i>suffix</i> <b>= 0)</b>
<i>$dir</i> <b>=</b> <i>pool</i><b>-&gt;dir2str(</b><i>$did</i><b>)</b>;
<i>dir</i> <b>=</b> <i>pool</i><b>.dir2str(</b><i>did</i><b>)</b>
<i>dir</i> <b>=</b> <i>pool</i><b>.dir2str(</b><i>did</i><b>)</b></pre> <p>Convert a string (directory) into an Id and back. If the string is currently not in the pool and <i>create</i> is false, zero is returned.</p>
 <pre><b>void add_dirstr(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>dir</i><b>, const char *</b><i>str</i><b>)</b>
<i>$data</i><b>-&gt;add_dirstr(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$dir</i><b>,</b> <i>$string</i><b>)</b>;
<i>data</i><b>.add_dirstr(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>dir</i><b>,</b> <i>string</i><b>)</b>
<i>data</i><b>.add_dirstr(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>dir</i><b>,</b> <i>string</i><b>)</b></pre> <p>Add a file path consisting of a dirname Id and a basename string.</p>
 <pre><b>bool add_solv(FILE *</b><i>fp</i><b>, int</b> <i>flags</i> <b>= 0)</b>
<i>$data</i><b>-&gt;add_solv(</b><i>$fp</i><b>)</b>;
<i>data</i><b>.add_solv(</b><i>fp</i><b>)</b>
<i>data</i><b>.add_solv(</b><i>fp</i><b>)</b></pre> <p>Replace a stub repodata object with the data from a solv file. This method automatically adds the REPO_USE_LOADING flag. It should only be used from a load callback.</p>
 <pre><b>void create_stubs()</b>
<i>$data</i><b>-&gt;create_stubs()</b>;
<i>data</i><b>.create_stubs()</b>
<i>data</i><b>.create_stubs()</b></pre> <p>Create stub repodatas from the information stored in the repodata meta area.</p>
 <pre><b>void extend_to_repo()</b>
<i>$data</i><b>-&gt;extend_to_repo()</b>;
<i>data</i><b>.extend_to_repo()</b>
<i>data</i><b>.extend_to_repo()</b></pre> <p>Extend the repodata so that it has the same size as the repo it belongs to. This method is needed when setting up a new extension repodata so that it matches the repository size. It is also needed when switching to a just written repodata extension to make the repodata match the written extension (which is always of the size of the repo).</p>
 <pre><b>&lt;equality&gt;</b>
<b>if (</b><i>$data1</i> <b>==</b> <i>$data2</i><b>)</b>
<b>if</b> <i>data1</i> <b>==</b> <i>data2</i><b>:</b>
<b>if</b> <i>data1</i> <b>==</b> <i>data2</i></pre> <p>Two repodata objects are equal if they belong to the same repository and have the same id.</p> <h3>DATA RETRIEVAL METHODS</h3> <pre><b>const char *lookup_str(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$string</i> <b>=</b> <i>$data</i><b>-&gt;lookup_str(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>string</i> <b>=</b> <i>data</i><b>.lookup_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>string</i> <b>=</b> <i>data</i><b>.lookup_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>const char *lookup_id(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$string</i> <b>=</b> <i>$data</i><b>-&gt;lookup_id(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>string</i> <b>=</b> <i>data</i><b>.lookup_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>string</i> <b>=</b> <i>data</i><b>.lookup_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>unsigned long long lookup_num(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, unsigned long long</b> <i>notfound</i> <b>= 0)</b>
my <i>$num</i> <b>=</b> <i>$data</i><b>-&gt;lookup_num(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>num</i> <b>=</b> <i>data</i><b>.lookup_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>num</i> <b>=</b> <i>data</i><b>.lookup_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>bool lookup_void(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$bool</i> <b>=</b> <i>$data</i><b>-&gt;lookup_void(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>bool</i> <b>=</b> <i>data</i><b>.lookup_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>bool</i> <b>=</b> <i>data</i><b>.lookup_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>Id *lookup_idarray(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>@ids</i> <b>=</b> <i>$data</i><b>-&gt;lookup_idarray(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>ids</i> <b>=</b> <i>data</i><b>.lookup_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>ids</i> <b>=</b> <i>data</i><b>.lookup_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>Chksum lookup_checksum(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$chksum</i> <b>=</b> <i>$data</i><b>-&gt;lookup_checksum(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>chksum</i> <b>=</b> <i>data</i><b>.lookup_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>chksum</i> <b>=</b> <i>data</i><b>.lookup_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Lookup functions. Return the data element stored in the specified solvable. The methods probably only make sense to retrieve data from the special SOLVID_META solvid that stores repodata meta information.</p> <h3>DATA STORAGE METHODS</h3> <pre><b>void set_str(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, const char *</b><i>str</i><b>)</b>
<i>$data</i><b>-&gt;set_str(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$str</i><b>)</b>;
<i>data</i><b>.set_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>str</i><b>)</b>
<i>data</i><b>.set_str(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>str</i><b>)</b></pre>  <pre><b>void set_id(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, DepId</b> <i>id</i><b>)</b>
<i>$data</i><b>-&gt;set_id(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$id</i><b>)</b>;
<i>data</i><b>.set_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>id</i><b>)</b>
<i>data</i><b>.set_id(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>id</i><b>)</b></pre>  <pre><b>void set_num(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, unsigned long long</b> <i>num</i><b>)</b>
<i>$data</i><b>-&gt;set_num(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$num</i><b>)</b>;
<i>data</i><b>.set_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>num</i><b>)</b>
<i>data</i><b>.set_num(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>num</i><b>)</b></pre>  <pre><b>void set_void(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
<i>$data</i><b>-&gt;set_void(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>data</i><b>.set_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>data</i><b>.set_void(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre>  <pre><b>void set_poolstr(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, const char *</b><i>str</i><b>)</b>
<i>$data</i><b>-&gt;set_poolstr(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$str</i><b>)</b>;
<i>data</i><b>.set_poolstr(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>str</i><b>)</b>
<i>data</i><b>.set_poolstr(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>str</i><b>)</b></pre>  <pre><b>void set_checksum(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Chksum *</b><i>chksum</i><b>)</b>
<i>$data</i><b>-&gt;set_checksum(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$chksum</i><b>)</b>;
<i>data</i><b>.set_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>chksum</i><b>)</b>
<i>data</i><b>.set_checksum(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>chksum</i><b>)</b></pre>  <pre><b>void set_sourcepkg(Id</b> <i>solvid</i><b>, const char *</b><i>sourcepkg</i><b>)</b>
<i>$data</i><b>.set_sourcepkg(</b><i>$solvid</i><b>,</b> <i>$sourcepkg</i><b>)</b>;
<i>data</i><b>.set_sourcepkg(</b><i>solvid</i><b>,</b> <i>sourcepkg</i><b>)</b>
<i>data</i><b>.set_sourcepkg(</b><i>solvid</i><b>,</b> <i>sourcepkg</i><b>)</b></pre>  <pre><b>void set_location(Id</b> <i>solvid</i><b>, unsigned int</b> <i>mediano</i><b>, const char *</b><i>location</i><b>)</b>
<i>$data</i><b>.set_location(</b><i>$solvid</i><b>,</b> <i>$mediano</i><b>,</b> <i>$location</i><b>)</b>;
<i>data</i><b>.set_location(</b><i>solvid</i><b>,</b> <i>mediano</i><b>,</b> <i>location</i><b>)</b>
<i>data</i><b>.set_location(</b><i>solvid</i><b>,</b> <i>mediano</i><b>,</b> <i>location</i><b>)</b></pre>  <pre><b>void add_idarray(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, DepId</b> <i>id</i><b>)</b>
<i>$data</i><b>-&gt;add_idarray(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$id</i><b>)</b>;
<i>data</i><b>.add_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>id</i><b>)</b>
<i>data</i><b>.add_idarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>id</i><b>)</b></pre>  <pre><b>Id new_handle()</b>
my <i>$handle</i> <b>=</b> <i>$data</i><b>-&gt;new_handle()</b>;
<i>handle</i> <b>=</b> <i>data</i><b>.new_handle()</b>
<i>handle</i> <b>=</b> <i>data</i><b>.new_handle()</b></pre>  <pre><b>void add_flexarray(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>, Id</b> <i>handle</i><b>)</b>
<i>$data</i><b>-&gt;add_flexarray(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>,</b> <i>$handle</i><b>)</b>;
<i>data</i><b>.add_flexarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>handle</i><b>)</b>
<i>data</i><b>.add_flexarray(</b><i>solvid</i><b>,</b> <i>keyname</i><b>,</b> <i>handle</i><b>)</b></pre>  <pre><b>void unset(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
<i>$data</i><b>-&gt;unset(</b><i>$solvid</i><b>,</b> <i>$keyname</i><b>)</b>;
<i>data</i><b>.unset(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b>
<i>data</i><b>.unset(</b><i>solvid</i><b>,</b> <i>keyname</i><b>)</b></pre> <p>Data storage methods. Probably only useful to store data in the special SOLVID_META solvid that stores repodata meta information. Note that repodata areas can have their own Id pool (see the REPO_LOCALPOOL flag), so be careful if you need to store ids. Arrays are created by calling the add function for every element. A flexarray is an array of sub-structures, call new_handle to create a new structure, use the handle as solvid to fill the structure with data and call add_flexarray to put the structure in an array.</p> <h2>THE DATAPOS CLASS</h2>
<p>Datapos objects describe a specific position in the repository data area. Thus they are only valid until the repository is modified in some way. Datapos objects can be created by the pos() and parentpos() methods of a Datamatch object or by accessing the “meta” attribute of a repository.</p> <h3>ATTRIBUTES</h3> <pre><b>Repo *repo;</b>                     /* read only */
<i>$data</i><b>-&gt;{repo}</b>
<i>data</i><b>.repo</b>
<i>data</i><b>.repo</b></pre> <p>Back pointer to repository object.</p> <h3>METHODS</h3> <pre><b>Dataiterator(Id</b> <i>keyname</i><b>, const char *</b><i>match</i><b>, int</b> <i>flags</i><b>)</b>
my <i>$di</i> <b>=</b> <i>$datapos</i><b>-&gt;Dataiterator(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>datapos</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>datapos</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre> <p>Create a Dataiterator at the position of the datapos object.</p>
 <pre><b>const char *lookup_deltalocation(unsigned int *</b><i>OUTPUT</i><b>)</b>
my <b>(</b><i>$location</i><b>,</b> <i>$mediano</i><b>) =</b> <i>$datapos</i><b>-&gt;lookup_deltalocation()</b>;
<i>location</i><b>,</b> <i>mediano</i> <b>=</b> <i>datapos</i><b>.lookup_deltalocation()</b>
<i>location</i><b>,</b> <i>mediano</i> <b>=</b> <i>datapos</i><b>.lookup_deltalocation()</b></pre> <p>Return a tuple containing the on-media location and an optional media number for a delta rpm. This obviously only works if the data position points to structure describing a delta rpm.</p>
 <pre><b>const char *lookup_deltaseq()</b>
my <i>$seq</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_deltaseq()</b>;
<i>seq</i> <b>=</b> <i>datapos</i><b>.lookup_deltaseq()</b>;
<i>seq</i> <b>=</b> <i>datapos</i><b>.lookup_deltaseq()</b>;</pre> <p>Return the delta rpm sequence from the structure describing a delta rpm.</p> <h3>DATA RETRIEVAL METHODS</h3> <pre><b>const char *lookup_str(Id</b> <i>keyname</i><b>)</b>
my <i>$string</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_str(</b><i>$keyname</i><b>)</b>;
<i>string</i> <b>=</b> <i>datapos</i><b>.lookup_str(</b><i>keyname</i><b>)</b>
<i>string</i> <b>=</b> <i>datapos</i><b>.lookup_str(</b><i>keyname</i><b>)</b></pre>  <pre><b>Id lookup_id(Id</b> <i>solvid</i><b>, Id</b> <i>keyname</i><b>)</b>
my <i>$id</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_id(</b><i>$keyname</i><b>)</b>;
<i>id</i> <b>=</b> <i>datapos</i><b>.lookup_id(</b><i>keyname</i><b>)</b>
<i>id</i> <b>=</b> <i>datapos</i><b>.lookup_id(</b><i>keyname</i><b>)</b></pre>  <pre><b>unsigned long long lookup_num(Id</b> <i>keyname</i><b>, unsigned long long</b> <i>notfound</i> <b>= 0)</b>
my <i>$num</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_num(</b><i>$keyname</i><b>)</b>;
<i>num</i> <b>=</b> <i>datapos</i><b>.lookup_num(</b><i>keyname</i><b>)</b>
<i>num</i> <b>=</b> <i>datapos</i><b>.lookup_num(</b><i>keyname</i><b>)</b></pre>  <pre><b>bool lookup_void(Id</b> <i>keyname</i><b>)</b>
my <i>$bool</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_void(</b><i>$keyname</i><b>)</b>;
<i>bool</i> <b>=</b> <i>datapos</i><b>.lookup_void(</b><i>keyname</i><b>)</b>
<i>bool</i> <b>=</b> <i>datapos</i><b>.lookup_void(</b><i>keyname</i><b>)</b></pre>  <pre><b>Id *lookup_idarray(Id</b> <i>keyname</i><b>)</b>
my <i>@ids</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_idarray(</b><i>$keyname</i><b>)</b>;
<i>ids</i> <b>=</b> <i>datapos</i><b>.lookup_idarray(</b><i>keyname</i><b>)</b>
<i>ids</i> <b>=</b> <i>datapos</i><b>.lookup_idarray(</b><i>keyname</i><b>)</b></pre>  <pre><b>Chksum lookup_checksum(Id</b> <i>keyname</i><b>)</b>
my <i>$chksum</i> <b>=</b> <i>$datapos</i><b>-&gt;lookup_checksum(</b><i>$keyname</i><b>)</b>;
<i>chksum</i> <b>=</b> <i>datapos</i><b>.lookup_checksum(</b><i>keyname</i><b>)</b>
<i>chksum</i> <b>=</b> <i>datapos</i><b>.lookup_checksum(</b><i>keyname</i><b>)</b></pre> <p>Lookup functions. Note that the returned Ids are always translated into the Ids of the global pool even if the repodata area contains its own pool.</p>
 <pre><b>Dataiterator Dataiterator(Id</b> <i>keyname</i><b>, const char *</b><i>match</i> <b>= 0, int</b> <i>flags</i> <b>= 0)</b>
my <i>$di</i> <b>=</b> <i>$datapos</i><b>-&gt;Dataiterator(</b><i>$keyname</i><b>,</b> <i>$match</i><b>,</b> <i>$flags</i><b>)</b>;
<i>di</i> <b>=</b> <i>datapos</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b>
<i>di</i> <b>=</b> <i>datapos</i><b>.Dataiterator(</b><i>keyname</i><b>,</b> <i>match</i><b>,</b> <i>flags</i><b>)</b></pre>  <pre><b>for my</b> <i>$d</i> <b>(</b><i>@$di</i><b>)</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i><b>:</b>
<b>for</b> <i>d</i> <b>in</b> <i>di</i></pre> <p>Iterate over the matching data elements. See the Dataiterator class for more information.</p> <h2>THE ALTERNATIVE CLASS</h2>
<p>An Alternative object describes a branch point in the solving process. The solver found more than one good way to fulfill a dependency and chose one. It recorded the other possibilities in the alternative object so that they can be presented to the user in the case a different solution is preferable.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                   /* read only */
<i>$alternative</i><b>-&gt;{solv}</b>
<i>alternative</i><b>.solv</b>
<i>alternative</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id type;</b>                        /* read only */
<i>$alternative</i><b>-&gt;{type}</b>
<i>alternative</i><b>.type</b>
<i>alternative</i><b>.type</b></pre> <p>The type of the alternative. Alternatives can be created because of rule fulfillment, because of recommended packages, and because of suggested packages (currently unused). See below for a list of valid types.</p>
 <pre><b>Rule rule;</b>                      /* read only */
<i>$alternative</i><b>-&gt;{rule}</b>
<i>alternative</i><b>.rule</b>
<i>alternative</i><b>.rule</b></pre> <p>The rule that caused the creation of the alternative (SOLVER_ALTERNATIVE_TYPE_RULE).</p>
 <pre><b>Dep *dep;</b>                       /* read only */
<i>$ruleinfo</i><b>-&gt;{dep}</b>
<i>ruleinfo</i><b>.dep</b>
<i>ruleinfo</i><b>.dep</b></pre> <p>The dependency that caused the creation of the alternative (SOLVER_ALTERNATIVE_TYPE_RECOMMENDS).</p>
 <pre><b>Dep *depsolvable;</b>               /* read only */
<i>$ruleinfo</i><b>-&gt;{depsolvable}</b>
<i>ruleinfo</i><b>.depsolvable</b>
<i>ruleinfo</i><b>.depsolvable</b></pre> <p>The package containing the dependency (SOLVER_ALTERNATIVE_TYPE_RECOMMENDS).</p>
 <pre><b>Solvable chosen;</b>                /* read only */
<i>$alternative</i><b>-&gt;{chosen}</b>
<i>alternative</i><b>.chosen</b>
<i>alternative</i><b>.chosen</b></pre> <p>The solvable that the solver chose from the alternative’s package set.</p> <h3>CONSTANTS</h3>
<p><b>SOLVER_ALTERNATIVE_TYPE_RULE</b></p>
<p>The alternative was created when fulfilling a rule.</p>
<p><b>SOLVER_ALTERNATIVE_TYPE_RECOMMENDS</b></p>
<p>The alternative was created when fulfilling a recommends dependency.</p>
<p><b>SOLVER_ALTERNATIVE_TYPE_SUGGESTS</b></p>
<p>The alternative was created when fulfilling a suggests dependency.</p> <h3>METHODS</h3> <pre><b>Solvable *choices()</b>
my <i>@choices</i> <b>=</b> <i>$alternative</i><b>-&gt;choices()</b>;
<i>choices</i> <b>=</b> <i>alternative</i><b>.choices</b>
<i>choices</i> <b>=</b> <i>alternative</i><b>.choices</b></pre> <p>Return the set of solvables that the solver could choose from when creating the alternative.</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$alternative</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>alternative</i><b>)</b>
<i>str</i> <b>=</b> <i>alternative</i><b>.to_s</b></pre> <p>Return a string describing the alternative.</p> <h2>THE DECISION CLASS</h2>
<p>A decision is created when the solver fulfills dependencies. It can be either to install a package to satisfy a dependency or to conflict a dependency because it conflicts with another package or its dependencies cannot be met. Most decisions are caused by rule processing, but there are some other types like orphaned package handling or weak dependency handling.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                   /* read only */
<i>$decision</i><b>-&gt;{solv}</b>
<i>decision</i><b>.solv</b>
<i>decision</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id p;</b>                           /* read only */
<i>$decision</i><b>-&gt;{p}</b>
<i>decision</i><b>.p</b>
<i>decision</i><b>.p</b></pre> <p>The decision package id, positive for installs and negative for conflicts.</p>
 <pre><b>int reason;</b>                     /* read only */
<i>$decision</i><b>-&gt;{reason}</b>
<i>decision</i><b>.reason</b>
<i>decision</i><b>.reason</b></pre> <p>The reason for the decision. See the SOLVER_REASON_ constants.</p>
 <pre><b>int infoid;</b>                     /* read only */
<i>$decision</i><b>-&gt;{infoid}</b>
<i>decision</i><b>.infoid</b>
<i>decision</i><b>.infoid</b></pre> <p>Extra info for the decision. This is the rule id for decisions caused by rule fulfillment.</p>
 <pre><b>Solvable solvable;</b>              /* read only */
<i>$decision</i><b>-&gt;{solvable}</b>
<i>decision</i><b>.solvable</b>
<i>decision</i><b>.solvable</b></pre> <p>The decision package object.</p>
 <pre><b>Rule rule()</b>                     /* read only */
<i>$decision</i><b>-&gt;{rule}</b>
<i>decision</i><b>.rule</b>
<i>decision</i><b>.rule</b></pre> <p>The rule object for decisions that where caused by rule fulfilment.</p> <h3>METHODS</h3> <pre><b>Ruleinfo info()</b>
my <i>$info</i> <b>=</b> <i>$decision</i><b>-&gt;info()</b>;
<i>info</i> <b>=</b> <i>decision</i><b>.info()</b>
<i>info</i> <b>=</b> <i>decision</i><b>.info()</b></pre> <p>Return a Ruleinfo object describing the decision. Some reasons like SOLVER_REASON_WEAKDEP are not caused by rules, but can be expressed by a Ruleinfo object.</p>
 <pre><b>Ruleinfo *allinfos()</b>
my <i>@infos</i> <b>=</b> <i>$decision</i><b>-&gt;allinfos()</b>;
<i>infos</i> <b>=</b> <i>decision</i><b>.allinfos()</b>
<i>infos</i> <b>=</b> <i>decision</i><b>.allinfos()</b></pre> <p>Same as info(), but all Ruleinfo objects describing the decision are returned.</p>
 <pre><b>const char *reasonstr()</b>
my <i>str</i> <b>=</b> <i>$decision</i><b>-&gt;reasonstr()</b>
<i>str</i> <b>=</b> <i>decision</i><b>.reasonstr()</b>
<i>str</i> <b>=</b> <i>decision</i><b>.reasonstr()</b></pre> <p>Return a string describing why a decision was done (but without the decision itself).</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$decison</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>decision</i><b>)</b>
<i>str</i> <b>=</b> <i>decision</i><b>.to_s</b></pre> <p>Return a string describing the decision (but without the reason).</p> <h2>THE DECISIONSET CLASS</h2>
<p>A decisionset consists of multiple decisions of the same reason and type that can be presented to the user as a single action.</p> <h3>ATTRIBUTES</h3> <pre><b>Solver *solv;</b>                   /* read only */
<i>$decision</i><b>-&gt;{solv}</b>
<i>decision</i><b>.solv</b>
<i>decision</i><b>.solv</b></pre> <p>Back pointer to solver object.</p>
 <pre><b>Id p;</b>                           /* read only */
<i>$decision</i><b>-&gt;{p}</b>
<i>decision</i><b>.p</b>
<i>decision</i><b>.p</b></pre> <p>The package id of the first decision, positive for installs and negative for conflicts.</p>
 <pre><b>int reason;</b>                     /* read only */
<i>$decision</i><b>-&gt;{reason}</b>
<i>decision</i><b>.reason</b>
<i>decision</i><b>.reason</b></pre> <p>The reason for the decisions in the set. See the SOLVER_REASON_ constants.</p>
 <pre><b>int type;</b>                       /* read only */
<i>$ruleinfo</i><b>-&gt;{type}</b>
<i>ruleinfo</i><b>.type</b>
<i>ruleinfo</i><b>.type</b></pre> <p>The type of the decision info. See the constant section of the solver class for the rule type list and the special type list.</p>
 <pre><b>Dep *dep;</b>                       /* read only */
<i>$ruleinfo</i><b>-&gt;{dep}</b>
<i>ruleinfo</i><b>.dep</b>
<i>ruleinfo</i><b>.dep</b></pre> <p>The dependency that caused the decision</p>
 <pre><b>Dep *dep_id;</b>                    /* read only */
<i>$ruleinfo</i><b>-&gt;{</b><i>dep_id</i><b>}</b>
<i>ruleinfo</i><b>.dep_id</b>
<i>ruleinfo</i><b>.dep_id</b></pre> <p>The Id of the dependency that caused the decision.</p> <h3>METHODS</h3> <pre><b>Decision *decisions()</b>
my <i>@decisions</i> <b>=</b> <i>$decisionset</i><b>-&gt;decisions()</b>;
<i>decisions</i> <b>=</b> <i>decisionset</i><b>.decisions()</b>
<i>decisions</i> <b>=</b> <i>decisionset</i><b>.decisions()</b></pre> <p>Return all the decisions of the set.</p>
 <pre><b>Solvable *solvables()</b>
my <i>@pkgs</i> <b>=</b> <i>$decisionset</i><b>-&gt;solvables()</b>;
<i>pkgs</i> <b>=</b> <i>decisionset</i><b>.solvables()</b>
<i>pkgs</i> <b>=</b> <i>decisionset</i><b>.solvables()</b></pre> <p>Return all the packages that were decided in the set.</p>
 <pre><b>const char *reasonstr()</b>
my <i>str</i> <b>=</b> <i>$decision</i><b>-&gt;reasonstr()</b>;
<i>str</i> <b>=</b> <i>decision</i><b>.reasonstr()</b>
<i>str</i> <b>=</b> <i>decision</i><b>.reasonstr()</b></pre> <p>Return a string describing why the decisions were done (but without the decisions themself).</p>
 <pre><b>&lt;stringification&gt;</b>
my <i>$str</i> <b>=</b> <i>$decison</i><b>-&gt;str</b>;
<i>str</i> <b>= str(</b><i>decision</i><b>)</b>
<i>str</i> <b>=</b> <i>decision</i><b>.to_s</b></pre> <p>Return a string describing the decisions (but without the reason).</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
