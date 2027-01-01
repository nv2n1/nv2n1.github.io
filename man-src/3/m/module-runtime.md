---
title: "Module::Runtime(3)"
name: "module-runtime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-runtime/"
description: "Module::Runtime – runtime module handling"
---

<p>Module::Runtime – runtime module handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Runtime qw(
        $module_name_rx is_module_name check_module_name
        module_notional_filename require_module);
    if($module_name =~ /\A$module_name_rx\z/o) { ...
    if(is_module_name($module_name)) { ...
    check_module_name($module_name);
    $notional_filename = module_notional_filename($module_name);
    require_module($module_name);
    use Module::Runtime qw(use_module use_package_optimistically);
    $bi = use_module("Math::BigInt", 1.31)-&gt;new("1_234");
    $widget = use_package_optimistically("Local::Widget")-&gt;new;
    use Module::Runtime qw(
        $top_module_spec_rx $sub_module_spec_rx
        is_module_spec check_module_spec
        compose_module_name);
    if($spec =~ /\A$top_module_spec_rx\z/o) { ...
    if($spec =~ /\A$sub_module_spec_rx\z/o) { ...
    if(is_module_spec("Standard::Prefix", $spec)) { ...
    check_module_spec("Standard::Prefix", $spec);
    $module_name = compose_module_name("Standard::Prefix", $spec);</code></pre><h2>DESCRIPTION</h2>
<p>The functions exported by this module deal with runtime handling of Perl modules, which are normally handled at compile time. This module avoids using any other modules, so that it can be used in low-level infrastructure.</p>
<p>The parts of this module that work with module names apply the same syntax that is used for barewords in Perl source. In principle this syntax can vary between versions of Perl, and this module applies the syntax of the Perl on which it is running. In practice the usable syntax hasn't changed yet. There's some intent for Unicode module names to be supported in the future, but this hasn't yet amounted to any consistent facility.</p>
<p>The functions of this module whose purpose is to load modules include workarounds for three old Perl core bugs regarding &quot;require&quot;. These workarounds are applied on any Perl version where the bugs exist, except for a case where one of the bugs cannot be adequately worked around in pure Perl.</p> <h3>Module name syntax</h3>
<p>The usable module name syntax has not changed from Perl 5.000 up to Perl 5.19.8. The syntax is composed entirely of ASCII characters. From Perl 5.6 onward there has been some attempt to allow the use of non-ASCII Unicode characters in Perl source, but it was fundamentally broken (like the entirety of Perl 5.6's Unicode handling) and remained pretty much entirely unusable until it got some attention in the Perl 5.15 series. Although Unicode is now consistently accepted by the parser in some places, it remains broken for module names. Furthermore, there has not yet been any work on how to map Unicode module names into filenames, so in that respect also Unicode module names are unusable.</p>
<p>The module name syntax is, precisely: the string must consist of one or more segments separated by &quot;::&quot;; each segment must consist of one or more identifier characters (ASCII alphanumerics plus &quot;_&quot;); the first character of the string must not be a digit. Thus &quot;&quot;IO::File&quot;&quot;, &quot;&quot;warnings&quot;&quot;, and &quot;&quot;foo::123::x_0&quot;&quot; are all valid module names, whereas &quot;&quot;IO::&quot;&quot; and &quot;&quot;1foo::bar&quot;&quot; are not. &quot;'&quot; separators are not permitted by this module, though they remain usable in Perl source, being translated to &quot;::&quot; in the parser.</p> <h3>Core bugs worked around</h3>
<p>The first bug worked around is core bug [perl #68590], which causes lexical state in one file to leak into another that is &quot;require&quot;d/&quot;use&quot;d from it. This bug is present from Perl 5.6 up to Perl 5.10, and is fixed in Perl 5.11.0. From Perl 5.9.4 up to Perl 5.10.0 no satisfactory workaround is possible in pure Perl. The workaround means that modules loaded via this module don't suffer this pollution of their lexical state. Modules loaded in other ways, or via this module on the Perl versions where the pure Perl workaround is impossible, remain vulnerable. The module Lexical::SealRequireHints provides a complete workaround for this bug.</p>
<p>The second bug worked around causes some kinds of failure in module loading, principally compilation errors in the loaded module, to be recorded in %INC as if they were successful, so later attempts to load the same module immediately indicate success. This bug is present up to Perl 5.8.9, and is fixed in Perl 5.9.0. The workaround means that a compilation error in a module loaded via this module won't be cached as a success. Modules loaded in other ways remain liable to produce bogus %INC entries, and if a bogus entry exists then it will mislead this module if it is used to re-attempt loading.</p>
<p>The third bug worked around causes the wrong context to be seen at file scope of a loaded module, if &quot;require&quot; is invoked in a location that inherits context from a higher scope. This bug is present up to Perl 5.11.2, and is fixed in Perl 5.11.3. The workaround means that a module loaded via this module will always see the correct context. Modules loaded in other ways remain vulnerable.</p> <h2>REGULAR EXPRESSIONS</h2>
<p>These regular expressions do not include any anchors, so to check whether an entire string matches a syntax item you must supply the anchors yourself.</p>
<dl> 
<dt>$module_name_rx</dt> 
<dd>Matches a valid Perl module name in bareword syntax.</dd> 
<dt>$top_module_spec_rx</dt> 
<dd>Matches a module specification for use with &quot;compose_module_name&quot;. where no prefix is being used.</dd> 
<dt>$sub_module_spec_rx</dt> 
<dd>Matches a module specification for use with &quot;compose_module_name&quot;, where a prefix is being used.</dd>
</dl> <h2>FUNCTIONS</h2> <h3>Basic module handling</h3>
<dl> 
<dt>is_module_name(ARG)</dt> 
<dd>Returns a truth value indicating whether <i>ARG</i> is a plain string satisfying Perl module name syntax as described for &quot;$module_name_rx&quot;.</dd> 
<dt>is_valid_module_name(ARG)</dt> 
<dd>Deprecated alias for &quot;is_module_name&quot;.</dd> 
<dt>check_module_name(ARG)</dt> 
<dd>Check whether <i>ARG</i> is a plain string satisfying Perl module name syntax as described for &quot;$module_name_rx&quot;. Return normally if it is, or &quot;die&quot; if it is not.</dd> 
<dt>module_notional_filename(NAME)</dt> 
<dd>Generates a notional relative filename for a module, which is used in some Perl core interfaces. The <i>NAME</i> is a string, which should be a valid module name (one or more &quot;::&quot;-separated segments). If it is not a valid name, the function &quot;die&quot;s. <p>The notional filename for the named module is generated and returned. This filename is always in Unix style, with &quot;/&quot; directory separators and a &quot;.pm&quot; suffix. This kind of filename can be used as an argument to &quot;require&quot;, and is the key that appears in %INC to identify a module, regardless of actual local filename syntax.</p> </dd> 
<dt>require_module(NAME)</dt> 
<dd>This is essentially the bareword form of &quot;require&quot;, in runtime form. The <i>NAME</i> is a string, which should be a valid module name (one or more &quot;::&quot;-separated segments). If it is not a valid name, the function &quot;die&quot;s. <p>The module specified by <i>NAME</i> is loaded, if it hasn't been already, in the manner of the bareword form of &quot;require&quot;. That means that a search through @INC is performed, and a byte-compiled form of the module will be used if available.</p> <p>The return value is as for &quot;require&quot;. That is, it is the value returned by the module itself if the module is loaded anew, or 1 if the module was already loaded.</p> </dd>
</dl> <h3>Structured module use</h3>
<dl> 
<dt>use_module(NAME[, VERSION])</dt> 
<dd>This is essentially &quot;use&quot; in runtime form, but without the importing feature (which is fundamentally a compile-time thing). The <i>NAME</i> is handled just like in &quot;require_module&quot; above: it must be a module name, and the named module is loaded as if by the bareword form of &quot;require&quot;. <p>If a <i>VERSION</i> is specified, the &quot;VERSION&quot; method of the loaded module is called with the specified <i>VERSION</i> as an argument. This normally serves to ensure that the version loaded is at least the version required. This is the same functionality provided by the <i>VERSION</i> parameter of &quot;use&quot;.</p> <p>On success, the name of the module is returned. This is unlike &quot;require_module&quot;, and is done so that the entire call to &quot;use_module&quot; can be used as a class name to call a constructor, as in the example in the synopsis.</p> </dd> 
<dt>use_package_optimistically(NAME[, VERSION])</dt> 
<dd>This is an analogue of &quot;use_module&quot; for the situation where there is uncertainty as to whether a package/class is defined in its own module or by some other means. It attempts to arrange for the named package to be available, either by loading a module or by doing nothing and hoping. <p>An attempt is made to load the named module (as if by the bareword form of &quot;require&quot;). If the module cannot be found then it is assumed that the package was actually already loaded by other means, and no error is signaled. That's the optimistic bit.</p> <p><i>Warning:</i> this optional module loading is liable to cause unreliable behaviour, including security problems. It interacts especially badly with having &quot;.&quot; in @INC, which was the default state of affairs in Perls prior to 5.25.11. If a package is actually defined by some means other than a module, then applying this function to it causes a spurious attempt to load a module that is expected to be non-existent. If a module actually exists under that name then it will be unintentionally loaded. If &quot;.&quot; is in @INC and this code is ever run with the current directory being one writable by a malicious user (such as <i>/tmp</i>), then the malicious user can easily cause the victim to run arbitrary code, by creating a module file under the predictable spuriously-loaded name in the writable directory. Generally, optional module loading should be avoided.</p> <p>This is mostly the same operation that is performed by the base pragma to ensure that the specified base classes are available. The behaviour of base was simplified in version 2.18, and later improved in version 2.20, and on both occasions this function changed to match.</p> <p>If a <i>VERSION</i> is specified, the &quot;VERSION&quot; method of the loaded package is called with the specified <i>VERSION</i> as an argument. This normally serves to ensure that the version loaded is at least the version required. On success, the name of the package is returned. These aspects of the function work just like &quot;use_module&quot;.</p> </dd>
</dl> <h3>Module name composition</h3>
<dl> 
<dt>is_module_spec(PREFIX, SPEC)</dt> 
<dd>Returns a truth value indicating whether <i>SPEC</i> is valid input for &quot;compose_module_name&quot;. See below for what that entails. Whether a <i>PREFIX</i> is supplied affects the validity of <i>SPEC</i>, but the exact value of the prefix is unimportant, so this function treats <i>PREFIX</i> as a truth value.</dd> 
<dt>is_valid_module_spec(PREFIX, SPEC)</dt> 
<dd>Deprecated alias for &quot;is_module_spec&quot;.</dd> 
<dt>check_module_spec(PREFIX, SPEC)</dt> 
<dd>Check whether <i>SPEC</i> is valid input for &quot;compose_module_name&quot;. Return normally if it is, or &quot;die&quot; if it is not.</dd> 
<dt>compose_module_name(PREFIX, SPEC)</dt> 
<dd>This function is intended to make it more convenient for a user to specify a Perl module name at runtime. Users have greater need for abbreviations and context-sensitivity than programmers, and Perl module names get a little unwieldy. <i>SPEC</i> is what the user specifies, and this function translates it into a module name in standard form, which it returns. <p><i>SPEC</i> has syntax approximately that of a standard module name: it should consist of one or more name segments, each of which consists of one or more identifier characters. However, &quot;/&quot; is permitted as a separator, in addition to the standard &quot;::&quot;. The two separators are entirely interchangeable.</p> <p>Additionally, if <i>PREFIX</i> is not &quot;undef&quot; then it must be a module name in standard form, and it is prefixed to the user-specified name. The user can inhibit the prefix addition by starting <i>SPEC</i> with a separator (either &quot;/&quot; or &quot;::&quot;).</p> </dd>
</dl> <h2>BUGS</h2>
<p>On Perl versions 5.7.2 to 5.8.8, if &quot;require&quot; is overridden by the &quot;CORE::GLOBAL&quot; mechanism, it is likely to break the heuristics used by &quot;use_package_optimistically&quot;, making it signal an error for a missing module rather than assume that it was already loaded. From Perl 5.8.9 onward, and on 5.7.1 and earlier, this module can avoid being confused by such an override. On the affected versions, a &quot;require&quot; override might be installed by Lexical::SealRequireHints, if something requires its bugfix but for some reason its XS implementation isn't available.</p> <h2>SEE ALSO</h2>
<ul> <li>Lexical::SealRequireHints</li> <li>base</li> <li>&quot;require&quot; in perlfunc</li> <li>&quot;use&quot; in perlfunc</li>
</ul> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004, 2006, 2007, 2009, 2010, 2011, 2012, 2014, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Copyright (C) 2025 Graham Knop &lt;haarg@haarg.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
