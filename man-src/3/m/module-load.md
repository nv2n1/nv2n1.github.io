---
title: "Module::Load(3)"
name: "module-load"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-load/"
description: "Module::Load – runtime require of both modules and files"
---

<p>Module::Load – runtime require of both modules and files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::Load;
  my $module = 'Data::Dumper';
  load Data::Dumper;     # loads that module, but not import any functions
                         # -&gt; cannot use 'Dumper' function
  load 'Data::Dumper';   # ditto
  load $module           # tritto
  autoload Data::Dumper; # loads that module and imports the default functions
                         # -&gt; can use 'Dumper' function
  my $script = 'some/script.pl'
  load $script;
  load 'some/script.pl';  # use quotes because of punctuations
  load thing;             # try 'thing' first, then 'thing.pm'
  load CGI, ':all';       # like 'use CGI qw[:standard]'</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Module::Load&quot; eliminates the need to know whether you are trying to require either a file or a module.</p>
<p>If you consult &quot;perldoc -f require&quot; you will see that &quot;require&quot; will behave differently when given a bareword or a string.</p>
<p>In the case of a string, &quot;require&quot; assumes you are wanting to load a file. But in the case of a bareword, it assumes you mean a module.</p>
<p>This gives nasty overhead when you are trying to dynamically require modules at runtime, since you will need to change the module notation (&quot;Acme::Comment&quot;) to a file notation fitting the particular platform you are on.</p>
<p>&quot;Module::Load&quot; eliminates the need for this overhead and will just DWYM.</p> <h3>Difference between &quot;load&quot; and &quot;autoload&quot;</h3>
<p>&quot;Module::Load&quot; imports the two functions - &quot;load&quot; and &quot;autoload&quot;</p>
<p>&quot;autoload&quot; imports the default functions automatically, but &quot;load&quot; do not import any functions.</p>
<p>&quot;autoload&quot; is usable under &quot;BEGIN{};&quot;.</p>
<p>Both the functions can import the functions that are specified.</p>
<p>Following codes are same.</p>

<pre>  load File::Spec::Functions, qw/splitpath/;
  autoload File::Spec::Functions, qw/splitpath/;
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>load</dt> 
<dd>Loads a specified module. <p>See &quot;Rules&quot; for detailed loading rule.</p> </dd> 
<dt>autoload</dt> 
<dd>Loads a specified module and imports the default functions. <p>Except importing the functions, 'autoload' is same as 'load'.</p> </dd> 
<dt>load_remote</dt> 
<dd>Loads a specified module to the specified package.  <pre>  use Module::Load 'load_remote';
  my $pkg = 'Other::Package';
  load_remote $pkg, 'Data::Dumper'; # load a module to 'Other::Package'
                                    # but do not import 'Dumper' function
    </pre> <p>A module for loading must be quoted.</p> <p>Except specifing the package and quoting module name, 'load_remote' is same as 'load'.</p> </dd> 
<dt>autoload_remote</dt> 
<dd>Loads a specified module and imports the default functions to the specified package.  <pre>  use Module::Load 'autoload_remote';
  my $pkg = 'Other::Package';
  autoload_remote $pkg, 'Data::Dumper'; # load a module to 'Other::Package'
                                        # and imports 'Dumper' function
    </pre> <p>A module for loading must be quoted.</p> <p>Except specifing the package and quoting module name, 'autoload_remote' is same as 'load_remote'.</p> </dd>
</dl> <h2>Rules</h2>
<p>All functions have the following rules to decide what it thinks you want:</p>
<ul> <li>If the argument has any characters in it other than those matching &quot;\w&quot;, &quot;:&quot; or &quot;'&quot;, it must be a file</li> <li>If the argument matches only &quot;[\w:']&quot;, it must be a module</li> <li>If the argument matches only &quot;\w&quot;, it could either be a module or a file. We will try to find &quot;file.pm&quot; first in @INC and if that fails, we will try to find &quot;file&quot; in @INC. If both fail, we die with the respective error messages.</li>
</ul> <h2>IMPORTS THE FUNCTIONS</h2>
<p>'load' and 'autoload' are imported by default, but 'load_remote' and 'autoload_remote' are not imported.</p>
<p>To use 'load_remote' or 'autoload_remote', specify at 'use'.</p>
<dl> 
<dt>&quot;load&quot;,&quot;autoload&quot;,&quot;load_remote&quot;,&quot;autoload_remote&quot;</dt> 
<dd>Imports the selected functions.  <pre>  # imports 'load' and 'autoload' (default)
  use Module::Load;
  # imports 'autoload' only
  use Module::Load 'autoload';
  # imports 'autoload' and 'autoload_remote', but don't import 'load';
  use Module::Load qw/autoload autoload_remote/;
    </pre> </dd> 
<dt>'all'</dt> 
<dd>Imports all the functions.  <pre>  use Module::Load 'all'; # imports load, autoload, load_remote, autoload_remote
    </pre> </dd> 
<dt>'','none',undef</dt> 
<dd>Not import any functions (&quot;load&quot; and &quot;autoload&quot; are not imported).  <pre>  use Module::Load '';
  use Module::Load 'none';
  use Module::Load undef;
    </pre> </dd>
</dl> <h2>Caveats</h2>
<p>Because of a bug in perl (#19213), at least in version 5.6.1, we have to hardcode the path separator for a require on Win32 to be &quot;/&quot;, like on Unix rather than the Win32 &quot;\&quot;. Otherwise perl will not read its own %INC accurately double load files if they are required again, or in the worst case, core dump.</p>
<p>&quot;Module::Load&quot; cannot do implicit imports, only explicit imports. (in other words, you always have to specify explicitly what you wish to import from a module, even if the functions are in that modules' @EXPORT)</p> <h2>SEE ALSO</h2>
<p>Module::Runtime provides functions for loading modules, checking the validity of a module name, converting a module name to partial &quot;.pm&quot; path, and related utility functions.</p>
<p>&quot;require&quot; in perlfunc &lt;https://metacpan.org/pod/perlfunc#require&gt; and &quot;use&quot; in perlfunc &lt;https://metacpan.org/pod/perlfunc#use&gt;.</p>
<p>Mojo::Loader is a &quot;class loader and plugin framework&quot;, and is included in the Mojolicious &lt;https://metacpan.org/release/Mojolicious&gt; distribution.</p>
<p>Module::Loader is a module for finding and loading modules in a given namespace, inspired by &quot;Mojo::Loader&quot;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Jonas B. Nielsen for making explicit imports work.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-module-load@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
