---
title: "CPANPLUS::Internals::Search(3)"
name: "cpanplus-internals-search"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-search/"
description: "CPANPLUS::Internals::Search – internals for searching for modules"
---

<p>CPANPLUS::Internals::Search – internals for searching for modules</p> <h2>SYNOPSIS</h2>
<pre><code>    my $aref = $cpan-&gt;_search_module_tree(
                        type    =&gt; 'package',
                        allow   =&gt; [qr/DBI/],
                    );
    my $aref = $cpan-&gt;_search_author_tree(
                        type    =&gt; 'cpanid',
                        data    =&gt; \@old_results,
                        verbose =&gt; 1,
                        allow   =&gt; [qw|KANE AUTRIJUS|],
                    );
    my $aref = $cpan-&gt;_all_installed( );</code></pre><h2>DESCRIPTION</h2>
<p>The functions in this module are designed to find module(objects) based on certain criteria and return them.</p> <h2>METHODS</h2> <h3>_search_module_tree( type =&gt; TYPE, allow =&gt; \@regexes, [data =&gt; \@previous_results ] )</h3>
<p>Searches the moduletree for module objects matching the criteria you specify. Returns an array ref of module objects on success, and false on failure.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>type</dt> 
<dd>This can be any of the accessors for the &quot;CPANPLUS::Module&quot; objects. This is a required argument.</dd> 
<dt>allow</dt> 
<dd>A set of rules, or more precisely, a list of regexes (via &quot;qr//&quot; or plain strings), that the &quot;type&quot; must adhere too. You can specify as many as you like, and it will be treated as an &quot;OR&quot; search. For an &quot;AND&quot; search, see the &quot;data&quot; argument. <p>This is a required argument.</p> </dd> 
<dt>data</dt> 
<dd>An arrayref of previous search results. This is the way to do an &quot;AND&quot; search -- &quot;_search_module_tree&quot; will only search the module objects specified in &quot;data&quot; if provided, rather than the moduletree itself.</dd>
</dl> <h3>_search_author_tree( type =&gt; TYPE, allow =&gt; \@regexex, [data =&gt; \@previous_results ] )</h3>
<p>Searches the authortree for author objects matching the criteria you specify. Returns an array ref of author objects on success, and false on failure.</p>
<p>It takes the following arguments:</p>
<dl> 
<dt>type</dt> 
<dd>This can be any of the accessors for the &quot;CPANPLUS::Module::Author&quot; objects. This is a required argument.</dd> 
<dt>allow</dt> 
<dd>A set of rules, or more precisely, a list of regexes (via &quot;qr//&quot; or plain strings), that the &quot;type&quot; must adhere too. You can specify as many as you like, and it will be treated as an &quot;OR&quot; search. For an &quot;AND&quot; search, see the &quot;data&quot; argument. <p>This is a required argument.</p> </dd> 
<dt>data</dt> 
<dd>An arrayref of previous search results. This is the way to do an &quot;and&quot; search -- &quot;_search_author_tree&quot; will only search the author objects specified in &quot;data&quot; if provided, rather than the authortree itself.</dd>
</dl> <h3><b>_all_installed()</b></h3>
<p>This function returns an array ref of module objects of modules that are installed on this system.</p>
