---
title: "laminfo(1)"
name: "laminfo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-laminfo/"
description: "laminfo – Display configuration information about LAM/MPI"
---

<p>laminfo – Display configuration information about LAM/MPI</p> <h2>SYNOPSIS</h2>
<pre><code>laminfo [-arch] [-config] [-help|-h] [-param type module]
[-parsable|-pretty] [-path item] [-version item scope]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-all</b></dt> 
<dd>Show all configuration information</dd> 
<dt><b>-arch</b></dt> 
<dd>Show architecture that LAM was configured for</dd> 
<dt><b>-config</b></dt> 
<dd>Show some information about LAM configuration</dd> 
<dt><b>-help</b></dt> 
<dd>Show help message</dd> 
<dt><b>-param</b></dt> 
<dd>Show SSI parameter(s) for a given SSI type and module</dd> 
<dt><b>-parsable</b></dt> 
<dd>Show output in an easily parsable format</dd> 
<dt><b>-path item</b></dt> 
<dd>Print a given configuration path</dd> 
<dt><b>-pretty</b></dt> 
<dd>Show output in a prettyprint format (default)</dd> 
<dt><b>-version</b></dt> 
<dd>Print some or part of a version number of a given item</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>laminfo</i> command is used to display information about a LAM/MPI installation. Particularly with the SSI run-time module selection system, the <i>laminfo</i> command can be useful to scripts and resource managers to determine the capabilities of the installed LAM/MPI in order to pass run-time parameters to MPI programs.</p>
<p>Output can be displayed in a &quot;pretty&quot; format (i.e., suitable for human reading) and also in a parsable format (i.e., suitable for easy parsing by scripts or other automated mechanisms). There are no other LAM API functions to retrieve this data (in any language); the <i>laminfo</i> command is the best mechanism to obtain any configuration information about LAM/MPI. The parsable output was designed such that common utilities such as <i>grep</i>, <i>awk</i>, <i>cut</i>, and <i>sed</i> can easily be used to extract relevant information.</p>
<p>Running <i>laminfo</i> with no arguments will display a subset of configuration parameters in the &quot;pretty&quot; format (see the EXAMPLES section, below). Several command line options are available to limit exactly which information is displayed. These options, when used in conjunction with the parsable output, can provide automated mechanisms specific information about the capabilities of LAM/MPI.</p> <h3>GENERAL PARAMETERS</h3>
<p>The <i>-pretty</i> and <i>-parsable</i> switches are used to select whether to display the output in &quot;pretty&quot; or machine-parsable format, respectively. If neither is specified, <i>-pretty</i> is the default.</p>
<p>The <i>-arch</i> switch will display the architecture that LAM/MPI was configured and compiled on.</p>
<p>The <i>-config</i> switch will display a set of configuration information about the MPI capabilities of LAM/MPI, such as whether there are C, C++, and Fortran MPI bindings available, whether there is MPI profiling support for C, C++, and Fortran, whether ROMIO support is available, whether IMPI support is available, whether debugging support is available (mostly for LAM/MPI maintainers), and whether LAM/MPI is &quot;purify clean&quot; (meaning that it is suitable for use with memory checking debuggers). Most of these are options to the LAM/MPI configure script, and are configure/compile-time selections that cannot be changed once LAM has been installed. While there is no fine-grained control to individually request each of these pieces of information, using <i>-config</i> in conjunction with <i>-parsable</i> and commands such as <i>grep</i> can return any individual piece of information.</p> <h3>PARAM PARAMETERS</h3>
<p>The <i>-param switch can be used to show available SSI parameters and</i> their default values. The type and module arguments can be used to specify a particular SSI type and/or module, or use the special keyword &quot;all&quot; to indicate all available SSI types/modules (respectively).</p>
<p>Available SSI types are:</p>
<dl> 
<dt>all</dt> 
<dd>Show all SSI types</dd> 
<dt>base</dt> 
<dd>Intrinsic LAM/MPI parameters</dd> 
<dt>boot</dt> 
<dd>Boot modules (e.g., lamboot)</dd> 
<dt>coll</dt> 
<dd>MPI collectives</dd> 
<dt>cr</dt> 
<dd>Checkpoint / restart</dd> 
<dt>RPI</dt> 
<dd>MPI point-to-point.</dd>
</dl>
<p>The names of the modules that are available are dependant upon which modules are available for any given type. See EXAMPLES, below, for example usage.</p> <h3>PATH PARAMETERS</h3>
<p>The <i>-path</i> switch returns various paths that were compiled into LAM/MPI. These were all decided when LAM was configured, and cannot be changed at run-time. However, knowing the location of these directories can be useful in order to find LAM data files, binaries, include files, etc. The <i>-path</i> switch takes a parameter: <i>item</i>. Possible values for <i>item</i> are:</p>
<dl> 
<dt>prefix</dt> 
<dd>Display the prefix directory for LAM/MPI</dd> 
<dt>bindir</dt> 
<dd>Display the directory where the LAM/MPI executables were installed</dd> 
<dt>libdir</dt> 
<dd>Display the directory where the LAM/MPI libraries were installed</dd> 
<dt>incdir</dt> 
<dd>Display the directory where the LAM/MPI include files were installed</dd> 
<dt>pkglibdir</dt> 
<dd>Display the directory where the LAM/MPI dynamic libraries were installed</dd> 
<dt>sysconfdir</dt> 
<dd>Display the directory where the LAM/MPI help and configuration files were installed</dd>
</dl>
<p>Note that although LAM's GNU <i>configure</i> script defaults to certain values for all of these directories based on the prefix (e.g., bindir is typically $prefix/bin), they can all be overriden by command line switches to <i>configure</i>, and should therefore never be assumed. Use <i>laminfo</i> to determine what values were selected at configure time.</p> <h3>VERSION PARAMETERS</h3>
<p>Since each SSI module in LAM/MPI is an independant entity in itself, it may have an entirely different version number than LAM/MPI itself. Indeed, each SSI module has three version numbers: the version of the base SSI API that it supports, the version of the component type API that it supports, and its own version number. Most users will only care about the last one (the module's own version number).</p>
<p>The <i>-path</i> switch takes two parameters: <i>item</i> and <i>scope</i>.</p>
<p>The <i>item</i> can be the main LAM version itself, any of the SSI types, or a specific SSI module. There are currently four kinds of SSI modules that can be queried: <i>boot</i>, <i>coll</i>, <i>rpi</i>, and <i>cr</i>. Hence, the version numbers that can be obtained from the <i>-version</i> switch are:</p>
<dl> 
<dt>lam</dt> 
<dd>The version of LAM/MPI</dd> 
<dt>boot</dt> 
<dd>The three versions of each boot SSI module</dd> 
<dt>boot:name</dt> 
<dd>The three versions of a specific boot SSI module</dd> 
<dt>coll</dt> 
<dd>The three versions of each coll SSI module</dd> 
<dt>coll:name</dt> 
<dd>The three versions of a specific coll SSI module</dd> 
<dt>rpi</dt> 
<dd>The three versions of each rpi SSI module</dd> 
<dt>rpi:name</dt> 
<dd>The three versions of a specific rpi SSI module</dd> 
<dt>cr</dt> 
<dd>The three versions of each cr SSI module</dd> 
<dt>cr:name</dt> 
<dd>The three versions of a specific cr SSI module</dd>
</dl>
<p>The <i>scope</i> argument describes what part of the version number to display. This allows either the full version number to be displayed, or any specific individual component of the version number. Valid values for <i>scope</i> are:</p>
<dl> 
<dt>full</dt> 
<dd>Display the full version number (i.e., all components). A sequence of rules are used to run all the components together into a single string. Generally: major and minor are always displayed, but other components are only displayed if they are not zero.</dd> 
<dt>major</dt> 
<dd>Display the major version number</dd> 
<dt>minor</dt> 
<dd>Display the minor version number</dd> 
<dt>release</dt> 
<dd>Display the release version number</dd> 
<dt>alpha</dt> 
<dd>Display the alpha version number. In the <i>full</i> scope, if nonzero, this number will be preceeded by &quot;a&quot;.</dd> 
<dt>beta</dt> 
<dd>Display the beta version number. In the <i>full</i> scope, if nonzero, this number will be preceeded by &quot;b&quot;.</dd> 
<dt>cvs</dt> 
<dd>Display whether LAM was installed from a CVS checkout. In pretty mode, this will be the string &quot;cvs&quot; if true, or blank if false. In parsable mode, this will be 1 if true, 0 if false.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>laminfo</dt> 
<dd>With no parameters, <i>laminfo</i> displays a default set of information about the LAM/MPI installation. This information includes:</dd>
</dl>
<dl> 
<dt>-</dt> 
<dd>Version of LAM/MPI</dd> 
<dt>-</dt> 
<dd>Installation prefix directory</dd> 
<dt>-</dt> 
<dd>Architecture that LAM/MPI is installed for</dd> 
<dt>-</dt> 
<dd>User who configured LAM/MPI</dd> 
<dt>-</dt> 
<dd>Time/datestamp when LAM/MPI was configured</dd> 
<dt>-</dt> 
<dd>Host that LAM/MPI was configured on</dd> 
<dt>-</dt> 
<dd>Whether MPI bindings are provided for C, C++, Fortran</dd> 
<dt>-</dt> 
<dd>Whether MPI profiling is available for C, C++, Fortran</dd> 
<dt>-</dt> 
<dd>Whether ROMIO support is included</dd> 
<dt>-</dt> 
<dd>Whether IMPI support is included</dd> 
<dt>-</dt> 
<dd>Whether debug support is included (mainly for LAM/MPI maintainers; specifically indicates whether --with-debug was used to configure LAM)</dd> 
<dt>-</dt> 
<dd>Whether LAM/MPI is &quot;purify clean&quot; (suitable for memory-checking debuggers; specifically indicates whether --with-purify was used to configure LAM)</dd> 
<dt>-</dt> 
<dd>List all boot, coll, and rpi SSI modules that are available, and their corresponding versions</dd>
</dl>
<dl> 
<dt>laminfo -parsable</dt> 
<dd>Display the same default set of information but in a machine-readable format.</dd> 
<dt>laminfo -all</dt> 
<dd>Display all information that is available to <i>laminfo</i>.</dd> 
<dt>laminfo -param all all</dt> 
<dd>Show all SSI parameters (and their corresponding default values) for all available SSI types and modules.</dd> 
<dt>laminfo -param rpi all</dt> 
<dd>Show all SSI parameters (and their corresponding default values) for all rpi SSI modules.</dd> 
<dt>laminfo -param rpi tcp</dt> 
<dd>Show all SSI parameters (and their corresponding default values) for the tcp rpi SSI module.</dd> 
<dt>laminfo -param rpi tcp -parsable</dt> 
<dd>Show all SSI parameters (and their corresponding default values) for the tcp rpi SSI module in a machine-readable format.</dd> 
<dt>laminfo -path bindir -path sysconfdir -parsable</dt> 
<dd>Display the directories where the LAM/MPI executables and help/configuration files were installed in a machine-readable format.</dd> 
<dt>laminfo -version lam full -parsable</dt> 
<dd>Display the full version of LAM/MPI in a machine-readable format.</dd> 
<dt>laminfo -version rpi:tcp full</dt> 
<dd>Show the full version of the TCP RPI SSI module.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lamssi(7), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), lamboot(1), lamwipe(1)</p>
