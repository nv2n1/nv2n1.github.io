---
title: "Module::Info(3)"
name: "module-info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-info/"
description: "Module::Info – Information about Perl modules"
---

<p>Module::Info – Information about Perl modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::Info;
  my $mod = Module::Info-&gt;new_from_file('Some/Module.pm');
  my $mod = Module::Info-&gt;new_from_module('Some::Module');
  my $mod = Module::Info-&gt;new_from_loaded('Some::Module');
  my @mods = Module::Info-&gt;all_installed('Some::Module');
  my $name    = $mod-&gt;name;
  my $version = $mod-&gt;version;
  my $dir     = $mod-&gt;inc_dir;
  my $file    = $mod-&gt;file;
  my $is_core = $mod-&gt;is_core;
  # Only available in perl 5.6.1 and up.
  # These do compile the module.
  my @packages = $mod-&gt;packages_inside;
  my @used     = $mod-&gt;modules_used;
  my @subs     = $mod-&gt;subroutines;
  my @isa      = $mod-&gt;superclasses;
  my @calls    = $mod-&gt;subroutines_called;
  # Check for constructs which make perl hard to predict.
  my @methods   = $mod-&gt;dynamic_method_calls;
  my @lines     = $mod-&gt;eval_string;    *UNIMPLEMENTED*
  my @lines     = $mod-&gt;gotos;          *UNIMPLEMENTED*
  my @controls  = $mod-&gt;exit_via_loop_control;      *UNIMPLEMENTED*
  my @unpredictables = $mod-&gt;has_unpredictables;    *UNIMPLEMENTED*
  # set/get Module::Info options
  $self-&gt;die_on_compilation_error(1);
  my $die_on_error = $mod-&gt;die_on_compilation_error;
  $self-&gt;safe(1);
  my $safe = $mod-&gt;safe;</code></pre><h2>DESCRIPTION</h2>
<p>Module::Info gives you information about Perl modules <b>without</b> <b>actually loading the module</b>. It actually isn't specific to modules and should work on any perl code.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<p>There are a few ways to specify which module you want information for. They all return Module::Info objects.</p>
<dl> 
<dt>new_from_file</dt> 
<dd> <pre>  my $module = Module::Info-&gt;new_from_file('path/to/Some/Module.pm');
    </pre> <p>Given a file, it will interpret this as the module you want information about. You can also hand it a perl script.</p> <p>If the file doesn't exist or isn't readable it will return false.</p> </dd> 
<dt>new_from_module</dt> 
<dd> <pre>  my $module = Module::Info-&gt;new_from_module('Some::Module');
  my $module = Module::Info-&gt;new_from_module('Some::Module', @INC);
    </pre> <p>Given a module name, @INC will be searched and the first module found used. This is the same module that would be loaded if you just say &quot;use Some::Module&quot;.</p> <p>If you give your own @INC, that will be used to search instead.</p> </dd> 
<dt>new_from_loaded</dt> 
<dd> <pre>  my $module = Module::Info-&gt;new_from_loaded('Some::Module');
    </pre> <p>Gets information about the currently loaded version of Some::Module. If it isn't loaded, returns false.</p> </dd> 
<dt>all_installed</dt> 
<dd> <pre>  my @modules = Module::Info-&gt;all_installed('Some::Module');
  my @modules = Module::Info-&gt;all_installed('Some::Module', @INC);
    </pre> <p>Like <b>new_from_module()</b>, except <i>all</i> modules in @INC will be returned, in the order they are found. Thus $modules[0] is the one that would be loaded by &quot;use Some::Module&quot;.</p> </dd>
</dl> <h3>Information without loading</h3>
<p>The following methods get their information without actually compiling the module.</p>
<dl> 
<dt><b>name</b></dt> 
<dd> <pre>  my $name = $module-&gt;name;
  $module-&gt;name($name);
    </pre> <p>Name of the module (ie. Some::Module).</p> <p>Module loaded using <b>new_from_file()</b> won't have this information in which case you can set it yourself.</p> </dd> 
<dt><b>version</b></dt> 
<dd> <pre>  my $version = $module-&gt;version;
    </pre> <p>Divines the value of $VERSION. This uses the same method as ExtUtils::MakeMaker and all caveats therein apply.</p> </dd> 
<dt><b>inc_dir</b></dt> 
<dd> <pre>  my $dir = $module-&gt;inc_dir;
    </pre> <p>Include directory in which this module was found. Module::Info objects created with <b>new_from_file()</b> won't have this info.</p> </dd> 
<dt><b>file</b></dt> 
<dd> <pre>  my $file = $module-&gt;file;
    </pre> <p>The absolute path to this module.</p> </dd> 
<dt><b>is_core</b></dt> 
<dd> <pre>  my $is_core = $module-&gt;is_core;
    </pre> <p>Checks if this module is the one distributed with Perl.</p> <p><b>NOTE</b> This goes by what directory it's in. It's possible that the module has been altered or upgraded from CPAN since the original Perl installation.</p> </dd> 
<dt><b>has_pod</b></dt> 
<dd> <pre>    my $has_pod = $module-&gt;has_pod;
    </pre> <p>Returns the location of the module's pod, which can be the module file itself, if the POD is inlined, the associated POD file, or nothing if there is no POD at all.</p> </dd>
</dl> <h3>Information that requires loading.</h3>
<p><b>WARNING!</b> From here down reliability drops rapidly!</p>
<p>The following methods get their information by compiling the module and examining the opcode tree. The module will be compiled in a separate process so as not to disturb the current program.</p>
<p>They will only work on 5.6.1 and up and requires the B::Utils module.</p>
<dl> 
<dt><b>packages_inside</b></dt> 
<dd> <pre>  my @packages = $module-&gt;packages_inside;
    </pre> <p>Looks for any explicit &quot;package&quot; declarations inside the module and returns a list. Useful for finding hidden classes and functionality (like Tie::StdHandle inside Tie::Handle).</p> <p><b>KNOWN BUG</b> Currently doesn't spot package changes inside subroutines.</p> </dd> 
<dt><b>package_versions</b></dt> 
<dd> <pre>  my %versions = $module-&gt;package_versions;
    </pre> <p>Returns a hash whose keys are the packages contained in the module (these are the same as what's returned by packages_inside()), and whose values are the versions of those packages.</p> </dd> 
<dt><b>modules_used</b></dt> 
<dd> <pre>  my @used = $module-&gt;modules_used;
    </pre> <p>Returns a list of all modules and files which may be &quot;use&quot;'d or &quot;require&quot;'d by this module.</p> <p><b>NOTE</b> These modules may be conditionally loaded, can't tell. Also can't find modules which might be used inside an &quot;eval&quot;.</p> </dd> 
<dt><b>modules_required</b></dt> 
<dd> <pre>  my %required = $module-&gt;modules_required;
    </pre> <p>Returns a list of all modules and files which may be &quot;use&quot;'d or &quot;require&quot;'d by this module, together with the minimum required version.</p> <p>The hash is keyed on the module/file name, the corrisponding value is an array reference containing the requied versions, or an empty array if no specific version was required.</p> <p><b>NOTE</b> These modules may be conditionally loaded, can't tell. Also can't find modules which might be used inside an &quot;eval&quot;.</p> </dd> 
<dt><b>subroutines</b></dt> 
<dd> <pre>  my %subs = $module-&gt;subroutines;
    </pre> <p>Returns a hash of all subroutines defined inside this module and some info about it. The key is the *full* name of the subroutine (ie. $subs{'Some::Module::foo'} rather than just $subs{'foo'}), value is a hash ref with information about the subroutine like so:</p>  <pre>    start   =&gt; line number of the first statement in the subroutine
    end     =&gt; line number of the last statement in the subroutine
    </pre> <p>Note that the line numbers may not be entirely accurate and will change as perl's backend compiler improves. They typically correspond to the first and last <i>run-time</i> statements in a subroutine. For example:</p>  <pre>    sub foo {
        package Wibble;
        $foo = &quot;bar&quot;;
        return $foo;
    }
    </pre> <p>Taking &quot;sub foo {&quot; as line 1, Module::Info will report line 3 as the start and line 4 as the end. &quot;package Wibble;&quot; is a compile-time statement. Again, this will change as perl changes.</p> <p>Note this only catches simple &quot;sub foo {...}&quot; subroutine declarations. Anonymous, autoloaded or eval'd subroutines are not listed.</p> </dd> 
<dt><b>superclasses</b></dt> 
<dd> <pre>  my @isa = $module-&gt;superclasses;
    </pre> <p>Returns the value of @ISA for this $module. Requires that $module-&gt;name be set to work.</p> <p><b>NOTE</b> <b>superclasses()</b> is currently cheating. See CAVEATS below.</p> </dd> 
<dt><b>subroutines_called</b></dt> 
<dd> <pre>  my @calls = $module-&gt;subroutines_called;
    </pre> <p>Finds all the methods and functions which are called inside the $module.</p> <p>Returns a list of hashes. Each hash represents a single function or method call and has the keys:</p>  <pre>    line        line number where this call originated
    class       class called on if its a class method
    type        function, symbolic function, object method, 
                class method, dynamic object method or 
                dynamic class method.
                (NOTE  This format will probably change)
    name        name of the function/method called if not dynamic
    </pre> </dd>
</dl> <h3>Information about Unpredictable Constructs</h3>
<p>Unpredictable constructs are things that make a Perl program hard to predict what its going to do without actually running it. There's nothing wrong with these constructs, but its nice to know where they are when maintaining a piece of code.</p>
<dl> 
<dt><b>dynamic_method_calls</b></dt> 
<dd> <pre>  my @methods = $module-&gt;dynamic_method_calls;
    </pre> <p>Returns a list of dynamic method calls (ie. &quot;$obj-&quot;$<b>method()</b>&gt;) used by the $module. @methods has the same format as the return value of <b>subroutines_called()</b>.</p> </dd>
</dl> <h3>Options</h3>
<p>The following methods get/set specific option values for the Module::Info object.</p>
<dl> 
<dt><b>die_on_compilation_error</b></dt> 
<dd> <pre>  $module-&gt;die_on_compilation_error(0); # default
  $module-&gt;die_on_compilation_error(1);
  my $flag = $module-&gt;die_on_compilation_error;
    </pre> <p>Sets/gets the &quot;die on compilation error&quot; flag. When the flag is off (default), and a module fails to compile, Module::Info simply emits a watning and continues. When the flag is on and a module fails to compile, Module::Info die()s with the same error message it would use in the warning.</p> </dd> 
<dt><b>safe</b></dt> 
<dd> <pre>  $module-&gt;safe(0); # default
  $module-&gt;safe(1); # be safer
  my $flag = $module-&gt;safe;
    </pre> <p>Sets/gets the &quot;safe&quot; flag. When the flag is enabled all operations requiring module compilation are forbidden and the version() method executes its code in a &quot;Safe&quot; compartment.</p> </dd> 
<dt><b>use_version</b></dt> 
<dd> <pre>  $module-&gt;use_version(0); # do not use version.pm (default)
  $module-&gt;use_version(1); # use version.pm, die if not present
  my $flag = $module-&gt;use_version;
    </pre> <p>Sets/gets the &quot;use_version&quot; flag. When the flag is enabled the 'version' method always returns a version object.</p> </dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Module-Info&gt;</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix, Module::InstalledVersion and lots of cargo-culting from B::Deparse.</p>
<p>Mattia Barbon &lt;mbarbon@cpan.org&gt; maintained the module from 2002 to 2013.</p>
<p>Neil Bowers &lt;neilb@cpan.org&gt; is the current maintainer.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>THANKS</h2>
<p>Many thanks to Simon Cozens and Robin Houston for letting me chew their ears about B.</p> <h2>CAVEATS</h2>
<p>Code refs in @INC are currently ignored. If this bothers you submit a patch.</p>
<p><b>superclasses()</b> is cheating and just loading the module in a separate process and looking at @ISA. I don't think its worth the trouble to go through and parse the opcode tree as it still requires loading the module and running all the BEGIN blocks. Patches welcome.</p>
<p>I originally was going to call <b>superclasses()</b> <b>isa()</b> but then I remembered that would be bad.</p>
<p>All the methods that require loading are really inefficient as they're not caching anything. I'll worry about efficiency later.</p>
