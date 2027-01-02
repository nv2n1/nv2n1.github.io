---
title: "comigrate(1)"
name: "comigrate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comigrate/"
description: "comigrate – managing package migrations from Debian unstable to testing"
---

<p>comigrate – managing package migrations from Debian <i>unstable</i> to <i>testing</i></p>
 <h2>SYNOPSIS</h2>
<pre><code>comigrate [options] [--heidi file] [--hints file]
comigrate [options] --update
comigrate [options] --migrate package
comigrate [options] --equivocal
comigrate [options] --excuses file [--svg]
comigrate [options] --explain dir</code></pre><h2>DESCRIPTION</h2>
<p><b>comigrate</b> is a tool designed to manage the migration of packages from Debian <i>unstable</i> to <i>testing</i>. It can be used in different ways. First, it can compute which packages can migrate into testing; it can output either an <i>HeidiResult</i> file listing the updated contents of testing, or a set of hints that can be fed to <i>Britney</i> to help it perform the migration. Second, it can output detailed reports of what prevents packages from migrating. Last, it can be used to interactively troubleshoot the migration of a given package.</p>
<p>Unless an alternative command is given, <b>comigrate</b> will perform package migration and output the corresponding <i>HeidiResult</i> file at the location indicated in the configuration file.</p>
 <h2>OPTIONS</h2> <h3>Commands</h3>
<p>The default behavior of <b>comigrate</b> is to compute which packages can migrate from <i>unstable</i> to <i>testing</i>. This behavior can be overriden by the options below.</p>

<dl> 
<dt><b>--equivocal</b></dt> 
<dd>Output the set of packages that can migrate without making any package non-installable but that will make it impossible to install some set of packages together (package co-installability would no be preserved). This makes it possible to find the packages that would be allowed to migrate when using the <b>--inst</b> option (preserving only package installability), but that could nonetheless be problematic.  </dd> 
<dt><b>--excuses</b><i> file</i></dt> 
<dd>Write to this HTML file a detailed explanation of why some packages cannot migrate. With the <b>--svg</b> option, an SVG graph is also included for each installability or co-installability issue (set of packages that one would not be able to install together anymore) that prevents the migration. The <b>dot</b> tool is required to produce these graphs.  </dd> 
<dt><b>--explain</b><i> dir</i></dt> 
<dd>This command is designed to produce a report that can be published over HTTP. An HTML file is created for each package that cannot migrate, providing a detailed explanation of why this package cannot migrate. A file listing co-installability issues (that is, set of packages that can no longer be installed together) that would result from forthcoming migrations is also created. The <b>--popcon</b> option can be used to specify popcon data to use for the report. The <b>dot</b> tool is required for this command.  </dd> 
<dt><b>--migrate</b><i> package</i></dt> 
<dd>Compute whether it is possible to migrate this source package. If this is indeed possible, a corresponding <i>Britney</i> hint is outputted, by default on the standard output (this can be overridden with the <b>--hints</b> option).  </dd> 
<dt><b>--update</b></dt> 
<dd>Initialize or update the data directory.  </dd>
</dl> <h3>Common Options</h3>
<dl> 
<dt><b>--arches</b><i> lst</i></dt> 
<dd>Comma-separated list of architectures to consider (default to all).  </dd> 
<dt><b>-c</b><i> file</i><b>, --config </b><i>file</i></dt> 
<dd>Use this Britney configuration file.   </dd>
</dl> <h3>Package Migration Options</h3>
<dl> 
<dt><b>--all-hints</b></dt> 
<dd>Show all hints. By default, hints consisting of a single package are omitted when outputting hints.  </dd> 
<dt><b>--break</b><i> sets</i></dt> 
<dd>Override the default migration constraint that set of packages that could be install together can still be installed together after migration (package co-installability). This option allows to specify that some precise set of packages can become non co-installable (or, in the case of a single package, that this package can become non installable). This is crucial to allow the migration of packages that are no longer compatible. The argument <i>sets</i> is a comma-separated list of sets of packages. Each set is either a list of binary package names separated by a vertical bar symbol |, or a wildcard _ standing for any package. We explain this option through examples. You can write <b>--break</b><i> libjpeg62-dev</i> to state that package <i>libjpeg62-dev</i> does not have to remain installable. But it is usually better to indicate that the package should remain installable but that it is fine if it is no longer installable with some other packages: <b>--break</b> <i>libjpeg62-dev,_</i>. You can be even more precise and specify that two given packages can become incompatible, but no other incompatibility should be introduced: <b>--break</b> <i>parallel,moreutils</i>. Finally, you can use the vertical bar symbol to factorize several sets of packages: <b>--break</b> <i>'unoconv,python-uno|docvert-libreoffice'</i> means that package <i>unoconv</i> does not have to remain installable together with <i>python-uno</i> nor <i>docvert-libreoffice</i>.  </dd> 
<dt><b>--heidi</b><i> HeidiResult</i></dt> 
<dd>Write the result of package migration to file <i>HeidiResult</i>. When <i>HeidiResult</i> is <b>-</b>, write to standard output. The option only make sense when no specific command is given.  </dd> 
<dt><b>--hints</b><i> file</i></dt> 
<dd>Output hints to this file. When <i>file</i> is <b>-</b>, write to standard output. This disable the ouput of the <i>HeidiResult</i> file, unless an explicit <b>--heidi</b> option is provided as well.  </dd> 
<dt><b>--inst</b></dt> 
<dd>When computing possible migration, only preserves single package installability. This is similar to what <i>Britney</i> does. The default is to ensure the stronger requirement that set of packages that could be install together can still be installed together after migration (that is, package co-installability).  </dd> 
<dt><b>--offset</b><i> n</i></dt> 
<dd>Move <i>n</i> days into the future. This is convenient to see what packages will be able to migrate in a few days.  </dd> 
<dt><b>--remove</b><i> pkg</i></dt> 
<dd>Compute package migration as if the source package <i>pkg</i> and its associated binary packages had been removed from <i>unstable</i>. This is a convenient way to migrate an important package when its migration is prevented by packages of low importance. Together with the <b>--migrate</b> command, this option can help finding out all issues preventing the migration of a given package.  </dd>
</dl> <h3>Command-Specific Options</h3>
<dl> 
<dt><b>--svg</b></dt> 
<dd>Include conflict graphs (in SVG format) in excuse output. This option only makes sense together with the <b>--excuses</b> option.  </dd> 
<dt><b>--popcon</b><i> file</i></dt> 
<dd>Use popcon data from this file. This option only makes sense together with the <b>--explain</b> option.  </dd> 
<dt><b>--source</b><i> url</i></dt> 
<dd>Download package information from the given url. This option only makes sense together with the <b>--update</b> option.  </dd>
</dl> <h3>Miscellaneous Options</h3>
<dl> 
<dt><b>--debug</b><i> name</i></dt> 
<dd>Activate debug option <i>name</i>. Use <b>--debug help</b> to list available debug options.</dd> 
<dt><b>-help</b>, <b>--help</b></dt> 
<dd>Print a usage message briefly summarizing the command-line options.</dd> 
<dt><b>--input</b><i> dir</i></dt> 
<dd>Select the directory containing Britney data.</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Disable on-disk caching.</dd> 
<dt><b>--proc</b><i> n</i></dt> 
<dd>Provide number of processors. Use 1 to disable concurrency. Defaults to use all processors.  </dd>
</dl> <h3>Ignored Options</h3>
<p>These two <i>Britney</i> options are currently ignored and are present only for compatibility.</p>
<dl> 
<dt><b>--control-files</b></dt> 
<dd>Currently ignored.</dd> 
<dt><b>-v</b></dt> 
<dd>Currently ignored.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To get started, you need to use a <i>Britney</i> configuration file <i>britney.conf</i>. The files specifies in particular the location of migration data (control files, hint files, ...). These data can then be downloaded (or updated) with the command below.</p>
<p> <br/> comigrate -c britney.conf --update</p>
<p>Running <b>comigrate</b> without option will make it behave like <i>Britney</i>: it will compute the set of packages that can migrate and write a corresponding <i>HeidiResult</i> file at the location indicated in the configuration file.</p>
<p> <br/> comigrate -c britney.conf</p>
<p>By default, <b>comigrate</b> is more picky than <i>Britney</i>: it will not allow packages to migrate if any set of packages that could be installed together can no longer be installed together. With the <b>--inst</b> option, <b>comigrate</b> will only check that packages remain installable, just like <i>Britney</i> does.</p>
<p> <br/> comigrate -c britney.conf --inst</p>
<p>Alternatively, you can get the set of <i>Britney</i> easy hints corresponding to the migration.</p>
<p> <br/> comigrate -c britney.conf --hints - --all-hints</p>
<p>The <b>--migrate</b> option will give you an explanation of why a package cannot migrate. (If the package can in fact migrate, the corresponding easy hint will be printed.)</p>
<p> <br/> comigrate -c britney.conf --migrate ghc</p>
<p>The <b>--remove</b> and <b>--break</b> options can be used together with this option to get a clear understand of what needs to be done to migrate the package.</p>
 <h2>AUTHOR</h2>
<p>Comigrate has been written by Jérôme Vouillon.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1) <br/> The tool Web page: &lt;<b>http://coinst.irill.org/comigrate</b>&gt;.</p>
