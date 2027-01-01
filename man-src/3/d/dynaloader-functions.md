---
title: "DynaLoader::Functions(3)"
name: "dynaloader-functions"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynaloader-functions/"
description: "DynaLoader::Functions – deconstructed dynamic C library loading"
---

<p>DynaLoader::Functions – deconstructed dynamic C library loading</p> <h2>SYNOPSIS</h2>
<pre><code>    use DynaLoader::Functions qw(
        loadable_for_module
        linkable_for_loadable linkable_for_module);
    $loadable = loadable_for_module("Acme::Widget");
    @linkable = linkable_for_loadable($loadable);
    @linkable = linkable_for_module("Acme::Widget");
    use DynaLoader::Functions qw(dyna_load dyna_resolve dyna_unload);
    $libh = dyna_load($loadable, {
                require_symbols =&gt; ["boot_Acme__Widget"],
            });
    my $bootfunc = dyna_resolve($libh, "boot_Acme__Widget");
    dyna_unload($libh);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a function-based interface to dynamic loading as used by Perl. Some details of dynamic loading are very platform-dependent, so correct use of these functions requires the programmer to be mindful of the space of platform variations.</p> <h2>FUNCTIONS</h2> <h3>File finding</h3>
<dl> 
<dt>loadable_for_module(MODULE_NAME)</dt> 
<dd><i>MODULE_NAME</i> must be the name of a Perl module, in bareword syntax with &quot;::&quot; separators. The named module is presumed to be an XS extension following standard conventions, and its runtime-loadable C library file is searched for. If found, the name of the library file is returned. If it cannot be found, the function &quot;die&quot;s with an informative error message. <p>If the named module is actually not an XS extension, or is not installed, or stores its C library in a non-standard place, there is a non-trivial danger that this function will find some other library file and believe it to be the right one. This function should therefore only be used when there is an expectation that the module is installed and would in normal operation load its corresponding C library.</p> </dd> 
<dt>linkable_for_loadable(LOADABLE_FILENAME)</dt> 
<dd>If symbols in one runtime-loadable C library are to be made available to another runtime-loadable C library, depending on the platform it may be necessary to refer to the exporting library when linking the importing library. Generally this is not required on Unix, but it is required on Windows. Where it is required to refer to the exporting library at link time, the file used may be the loadable library file itself, or may be a separate file used only for this purpose. Given the loadable form of an exporting library, this function determines what is required at link time for an importing library. <p><i>LOADABLE_FILENAME</i> must be the name of a runtime-loadable C library file. The function checks what is required to link a library that will at runtime import symbols from this library. It returns a list (which will be empty on many platforms) of names of files that must be used as additional objects when linking the importing library.</p> </dd> 
<dt>linkable_for_module(MODULE_NAME)</dt> 
<dd>Performs the job of &quot;linkable_for_loadable&quot; (which see for explanation), but based on a module name instead of a loadable library filename. <p><i>MODULE_NAME</i> must be the name of a Perl module, in bareword syntax with &quot;::&quot; separators. The function checks what is required to link a library that will at runtime import symbols from the loadable C library associated with the module. It returns a list (which will be empty on many platforms) of names of files that must be used as additional objects when linking the importing library.</p> </dd>
</dl> <h3>Low-level dynamic loading</h3>
<dl> 
<dt>dyna_load(LOADABLE_FILENAME[, OPTIONS])</dt> 
<dd>Dynamically load the runtime-loadable C library in the file named <i>LOADABLE_FILENAME</i>. The process is influenced by optional information supplied in the hash referenced by <i>OPTIONS</i>. On the platforms that make dynamic loading easiest it is not necessary to supply any options (in which case the parameter may be omitted), but if wide portability is required then some options are required. The permitted keys in the <i>OPTIONS</i> hash are:</dd>
</dl> <dl> 
<dt><b>resolve_using</b></dt> 
<dd>Reference to an array, default empty, of names of additional library files required to supply symbols used by the library being loaded. On most platforms this is not used. On those platforms where it is required, the need for this will be known by whatever generated the library to be loaded, and it will normally be set by a bootstrap file (see <b>use_bootstrap_options</b> below).</dd> 
<dt><b>require_symbols</b></dt> 
<dd>Reference to an array, default empty, of names of symbols expected to be found in the library being loaded. On most platforms this is not used, but on some a library cannot be loaded without naming at least one symbol for which a need can be satisfied by the library.</dd> 
<dt><b>use_bootstrap_options</b></dt> 
<dd>Truth value, default false, controlling whether a &quot;bootstrap&quot; file will be consulted as an additional source of options to control loading. The &quot;bootstrap&quot; file, if it exists, is located in the same directory as the loadable library file, and has a similar name differing only in its &quot;.bs&quot; ending.</dd> 
<dt><b>symbols_global</b></dt> 
<dd>Truth value, default false, indicating whether symbols found in the library being loaded must be made available to subsequently-loaded libraries. Depending on platform, symbols may be so available even if it is not requested. Some platforms, on the other hand, can't provide this facility. <p>On platforms incapable of making loaded symbols globally available, currently loading is liable to claim success while leaving the symbols de facto unavailable. It is intended that in the future such platforms will instead generate an exception when this facility is requested.</p> </dd> 
<dt><b>unresolved_action</b></dt> 
<dd>String keyword indicating what should be done if unresolved symbols are detected while loading the library. It may be &quot;<b>ERROR</b>&quot; (default) to treat it as an error, &quot;<b>WARN</b>&quot; to emit a warning, or &quot;<b>IGNORE</b>&quot; to ignore the situation. Some platforms can't detect this problem, so passing this check doesn't guarantee that there won't be any runtime problems due to unresolved symbols.</dd>
</dl> <p>On success, returns a handle that can be used to refer to the loaded library for subsequent calls to &quot;dyna_resolve&quot; and &quot;dyna_unload&quot;. On failure, &quot;die&quot;s.</p> <dl> 
<dt>dyna_resolve(LIBRARY_HANDLE, SYMBOL_NAME[, OPTIONS])</dt> 
<dd>Resolve the symbol <i>SYMBOL</i> in the previously-loaded library identified by the <i>LIBRARY_HANDLE</i>. The process is influenced by optional information supplied in the hash referenced by <i>OPTIONS</i>. The permitted keys in the <i>OPTIONS</i> hash are:</dd>
</dl> <dl> 
<dt><b>unresolved_action</b></dt> 
<dd>String keyword indicating what should be done if the symbol cannot be resolved. It may be &quot;<b>ERROR</b>&quot; (default) to treat it as an error, &quot;<b>WARN</b>&quot; to emit a warning and return &quot;undef&quot;, or &quot;<b>IGNORE</b>&quot; to return &quot;undef&quot; without a warning.</dd>
</dl> <p>On success, returns the value of the specified symbol, in a platform-dependent format. Returns &quot;undef&quot; if the symbol could not be resolved and this is not being treated as an error.</p> <dl> 
<dt>dyna_unload(LIBRARY_HANDLE[, OPTIONS])</dt> 
<dd>Unload the previously-loaded library identified by the <i>LIBRARY_HANDLE</i>. The process is influenced by optional information supplied in the hash referenced by <i>OPTIONS</i>. The permitted keys in the <i>OPTIONS</i> hash are:</dd>
</dl> <dl> 
<dt><b>fail_action</b></dt> 
<dd>String keyword indicating what should be done if unloading detectably fails. It may be &quot;<b>ERROR</b>&quot; (default) to treat it as an error, &quot;<b>WARN</b>&quot; to emit a warning, or &quot;<b>IGNORE</b>&quot; to ignore the situation.</dd>
</dl> <p>On some platforms unloading is not possible. On any platform, unloading can be expected to cause mayhem if any code from the library is currently executing, if there are any live references to data in the library, or if any symbols provided by the library are referenced by any subsequently-loaded library.</p> <h2>SEE ALSO</h2>
<p>DynaLoader, ExtUtils::CBuilder, XSLoader</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011, 2012, 2013, 2017, 2023 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
