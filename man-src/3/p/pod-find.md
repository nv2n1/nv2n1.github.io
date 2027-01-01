---
title: "Pod::Find(3)"
name: "pod-find"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-find/"
description: "Pod::Find – find POD documents in directory trees"
---

<p>Pod::Find – find POD documents in directory trees</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Find qw(pod_find simplify_name);
  my %pods = pod_find({ -verbose =&gt; 1, -inc =&gt; 1 });
  foreach(keys %pods) {
     print "found library POD `$pods{$_}' in $_\n";
  }
  print "podname=",simplify_name('a/b/c/mymodule.pod'),"\n";
  $location = pod_where( { -inc =&gt; 1 }, "Pod::Find" );</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE: This module is considered legacy; modern Perl releases (5.31.1 and</b> <b>higher) are going to remove Pod-Parser from core and use Pod::Simple</b> <b>for all things POD.</b></p>
<p><b>Pod::Find</b> provides a set of functions to locate POD files. Note that no function is exported by default to avoid pollution of your namespace, so be sure to specify them in the <b>use</b> statement if you need them:</p>

<pre>  use Pod::Find qw(pod_find);
</pre>
<p>From this version on the typical SCM (software configuration management) directories are ignored. These are: RCS, CVS, SCCS, .svn, .hg, .git, .sync</p> <h3>&quot;pod_find( { %opts } , @directories )&quot;</h3>
<p>The function <b>pod_find</b> searches for POD documents in a given set of files and/or directories. It returns a hash with the file names as keys and the POD name as value. The POD name is derived from the file name and its position in the directory tree.</p>
<p>E.g. when searching in <i>$HOME</i><i>/perl5lib</i>, the file <i></i><i>$HOME</i><i>/perl5lib/MyModule.pm</i> would get the POD name <i>MyModule</i>, whereas <i></i><i>$HOME</i><i>/perl5lib/Myclass/Subclass.pm</i> would be <i>Myclass::Subclass</i>. The name information can be used for POD translators.</p>
<p>Only text files containing at least one valid POD command are found.</p>
<p>A warning is printed if more than one POD file with the same POD name is found, e.g. <i>CPAN.pm</i> in different directories. This usually indicates duplicate occurrences of modules in the <i>@INC</i><i></i> search path.</p>
<p><b>OPTIONS</b> The first argument for <b>pod_find</b> may be a hash reference with options. The rest are either directories that are searched recursively or files. The POD names of files are the plain basenames with any Perl-like extension (.pm, .pl, .pod) stripped.</p>
<dl> 
<dt>&quot;-verbose =&gt; 1&quot;</dt> 
<dd>Print progress information while scanning.</dd> 
<dt>&quot;-perl =&gt; 1&quot;</dt> 
<dd>Apply Perl-specific heuristics to find the correct PODs. This includes stripping Perl-like extensions, omitting subdirectories that are numeric but do <i>not</i> match the current Perl interpreter's version id, suppressing <i>site_perl</i> as a module hierarchy name etc.</dd> 
<dt>&quot;-script =&gt; 1&quot;</dt> 
<dd>Search for PODs in the current Perl interpreter's installation <b>scriptdir</b>. This is taken from the local Config module.</dd> 
<dt>&quot;-inc =&gt; 1&quot;</dt> 
<dd>Search for PODs in the current Perl interpreter's <i>@INC</i><i></i> paths. This automatically considers paths specified in the &quot;PERL5LIB&quot; environment as this is included in <i></i><i>@INC</i><i></i> by the Perl interpreter itself.</dd>
</dl> <h3>simplify_name( $str )</h3>
<p>The function <b>simplify_name</b> is equivalent to <b>basename</b>, but also strips Perl-like extensions (.pm, .pl, .pod) and extensions like <i>.bat</i>, <i>.cmd</i> on Win32 and OS/2, or <i>.com</i> on VMS, respectively.</p> <h3>&quot;pod_where( { %opts }, $pod )&quot;</h3>
<p>Returns the location of a pod document given a search directory and a module (e.g. &quot;File::Find&quot;) or script (e.g. &quot;perldoc&quot;) name.</p>
<p>Options:</p>
<dl> 
<dt>&quot;-inc =&gt; 1&quot;</dt> 
<dd>Search @INC for the pod and also the &quot;scriptdir&quot; defined in the Config module.</dd> 
<dt>&quot;-dirs =&gt; [ $dir1, $dir2, ... ]&quot;</dt> 
<dd>Reference to an array of search directories. These are searched in order before looking in @INC (if <b>-inc</b>). Current directory is used if none are specified.</dd> 
<dt>&quot;-verbose =&gt; 1&quot;</dt> 
<dd>List directories as they are searched</dd>
</dl>
<p>Returns the full path of the first occurrence to the file. Package names (eg 'A::B') are automatically converted to directory names in the selected directory. (eg on unix 'A::B' is converted to 'A/B'). Additionally, '.pm', '.pl' and '.pod' are appended to the search automatically if required.</p>
<p>A subdirectory <i>pod/</i> is also checked if it exists in any of the given search directories. This ensures that e.g. perlfunc is found.</p>
<p>It is assumed that if a module name is supplied, that that name matches the file name. Pods are not opened to check for the 'NAME' entry.</p>
<p>A check is made to make sure that the file that is found does contain some pod documentation.</p> <h3>&quot;contains_pod( $file , $verbose )&quot;</h3>
<p>Returns true if the supplied filename (not POD module) contains some pod information.</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Marek Rouchal &lt;marekr@cpan.org&gt;, heavily borrowing code from Nick Ing-Simmons' PodToHtml.</p>
<p>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt; provided &quot;pod_where&quot; and &quot;contains_pod&quot;.</p>
<p><b>Pod::Find</b> is part of the Pod::Parser distribution.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser, Pod::Checker, perldoc</p>
