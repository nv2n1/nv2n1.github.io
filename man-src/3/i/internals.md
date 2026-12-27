---
title: "Internals(3)"
name: "internals"
section: "3"
letter: "i"
url: "/docs/linux/man/3-internals/"
description: "Internals – Reserved special namespace for internals related functions"
---

<p>Internals – Reserved special namespace for internals related functions</p> <h2>SYNOPSIS</h2>
<pre><code>    $is_ro= Internals::SvREADONLY($x)
    $refcnt= Internals::SvREFCNT($x)
    hv_clear_placeholders(%hash);
    if (Internals::stack_refcounted &amp; 1) { .... }</code></pre><h2>DESCRIPTION</h2>
<p>The Internals namespace is used by the core Perl development team to expose certain low level internals routines for testing and other purposes.</p>
<p>In theory these routines were not and are not intended to be used outside of the perl core, and are subject to change and removal at any time.</p>
<p>In practice people have come to depend on these over the years, despite being historically undocumented, so we will provide some level of forward compatibility for some time. Nevertheless you can assume that any routine documented here is experimental or deprecated and you should find alternatives to their use.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>SvREFCNT(THING [, $value])</dt> 
<dd>Historically Perl has been a refcounted language. This means that each variable tracks how many things reference it, and when the variable is no longer referenced it will automatically free itself. In theory Perl code should not have to care about this, and in a future version Perl might change to some other strategy, although in practice this is unlikely. <p>This function allows one to violate the abstraction of variables and get or set the refcount of a variable, and in generally is really only useful in code that is testing refcount behavior.</p> <p>*NOTE* You are strongly discouraged from using this function in non-test code and especially discouraged from using the set form of this function. The results of doing so may result in segmentation faults or other undefined behavior.</p> </dd> 
<dt>SvREADONLY(THING, [, $value])</dt> 
<dd>Set or get whether a variable is readonly or not. Exactly what the readonly flag means depend on the type of the variable affected and the version of perl used. <p>You are strongly discouraged from using this function directly. It is used by various core modules, like &quot;Hash::Util&quot;, and the &quot;constant&quot; pragma to implement higher-level behavior which should be used instead.</p> <p>See the core implementation for the exact meaning of the readonly flag for each internal variable type.</p> </dd> 
<dt>hv_clear_placeholders(%hash)</dt> 
<dd>Clear any placeholders from a locked hash. Should not be used directly. You should use the wrapper functions provided by Hash::Util instead. As of 5.25 also available as  Hash::Util::_clear_placeholders(%hash) </dd> 
<dt>stack_refcounted</dt> 
<dd>Returns an integer indicating whether the perl binary has been configured and built with an argument stack which reference-counts any items pushed onto it. The value should be treated as flag bits. Currently only bit 0 is used, indicating that &quot;PERL_RC_STACK&quot; was enabled during the build.</dd>
</dl> <h2>AUTHOR</h2>
<p>Perl core development team.</p> <h2>SEE ALSO</h2>
<p>perlguts Hash::Util constant universal.c</p>
