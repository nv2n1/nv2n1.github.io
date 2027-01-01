---
title: "PDL::AutoLoader(3)"
name: "pdl-autoloader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-autoloader/"
description: "PDL::AutoLoader – MatLab style AutoLoader for PDL"
---

<p>PDL::AutoLoader – MatLab style AutoLoader for PDL</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::AutoLoader;
 $x = func1(...);   # Load file func1.pdl
 $y = func2(...);   # Load file func2.pdl
 $PDL::AutoLoader::Rescan = 1; # Enable re-scanning</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a MatLab style AutoLoader for PDL. If an unknown function func() is called, PDL looks for a file called &quot;func.pdl&quot;. If it finds one, it compiles the file and calls the function &quot;func&quot;.</p>
<p>The list of directories to search in is given by the shell environment variable &quot;PDLLIB&quot;. This is a colon-separated list of directories. On MSWindows systems, is it a <i>semicolon</i> -separated list of directories.</p>
<p>For example, in csh:</p>

<pre>  setenv PDLLIB &quot;/home/joe/pdllib:/local/pdllib&quot;
</pre>
<p><b>Note</b>: This variable is unrelated to Perl's &quot;PERL5LIB&quot;.</p>
<p>If you add a leading '+' on a directory name, PDL will search the entire directory tree below that point. Internally, PDL stores the directory list in the variable @PDLLIB, which can be modified at run time.</p>
<p>For example, in csh:</p>

<pre>  setenv PDLLIB &quot;+/home/joe/PDL&quot;
</pre>
<p>will search /home/joe/PDL and all its subdirectories for .pdl files.</p> <h3>AUTO-SCANNING</h3>
<p>The variable $PDL::AutoLoader::Rescan controls whether files are automatically re-scanned for changes at the &quot;perldl&quot; command line.</p>
<p>If &quot;$PDL::AutoLoader::Rescan == 1&quot; and the file is changed then the new definition is reloaded auto-matically before executing the &quot;perldl&quot; command line. Which means in practice you can edit files, save changes and have &quot;perldl&quot; see the changes automatically.</p>
<p>The default is '0' - i.e. to have this feature disabled.</p>
<p>As this feature is only pertinent to the PDL shell it imposes no overhead on PDL scripts. Yes Bob you can have your cake and eat it too!</p>
<p>Note: files are only re-evaled if they are determined to have been changed according to their date/time stamp.</p>
<p>No doubt this interface could be improved upon some more. :-)</p> <h3>Sample file:</h3>
<pre> sub foo { # file 'foo.pdl' - define the 'foo' function
   my $x=shift;
   return sqrt($x**2 + $x**3 + 2);
 }
 1; # File returns true (i.e. loaded successfully)
</pre> <h2>AUTHOR</h2>
<p>Copyright(C) 1997 Karl Glazebrook (kgb@aaoepp.aao.gov.au); several extensions by Craig DeForest (deforest@boulder.swri.edu) All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p> <h2>BUGS</h2>
<p>No doubt this interface could be improved upon some more. :-)</p>
<p>Will probably be quite slow if &quot;$PDL::AutoLoader::Rescan == 1&quot; and thousands of functions have been autoloaded.</p>
<p>There could be a race condition in which the file changes while the internal autoloader code is being executed but it should be harmless.</p>
<p>Probably has not been tested enough!</p> <h2>SEE ALSO</h2>
<p>For an alternative approach to managing a personal collaction of modules and functions, see local::lib.</p> <h3>PDL::AutoLoader::expand_path</h3>
<p>Expand a compactified path into a dir list</p>
<p>You supply a pathlist and leading '+' and '~' characters get expanded into full directories. Normally you don't want to use this -- it's internal to the autoloader -- but some utilities, like the online documentation searcher, need to be able to use it.</p>
