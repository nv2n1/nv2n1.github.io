---
title: "App::CELL::Config(3)"
name: "app-cell-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-config/"
description: "App::CELL::Config – load, store, and dispense meta parameters, core parameters, and site parameters"
---

<p>App::CELL::Config -- load, store, and dispense meta parameters, core parameters, and site parameters</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Config qw( $meta $core $site );
    # get a parameter value (returns value or undef)
    my $value;
    $value = $meta-&gt;MY_PARAM;
    $value = $core-&gt;MY_PARAM;
    $value = $site-&gt;MY_PARAM;
    # set a meta parameter
    $meta-&gt;set( 'MY_PARAM', 42 );
    # set an as-yet undefined core/site parameter
    $core-&gt;set( 'MY_PARAM', 42 );
    $site-&gt;set( 'MY_PARAM', 42 );</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the App::CELL::Config module is to maintain and provide access to three package variables, $meta, $core, and $site, which are actually singleton objects, containing configuration parameters loaded by App::CELL::Load from files in the distro sharedir and the site configuration directory, if any.</p>
<p>For details, read App::CELL::Guilde.</p> <h2>EXPORTS</h2>
<p>This module exports three scalars: the 'singleton' objects $meta, $core, and $site.</p> <h2>SUBROUTINES</h2> <h3>AUTOLOAD</h3>
<p>The &quot;AUTOLOAD&quot; routine handles calls that look like this: <br/> $meta-&gt;MY_PARAM <br/> $core-&gt;MY_PARAM <br/> $site-&gt;MY_PARAM</p> <h3>DESTROY</h3>
<p>For some reason, Perl 5.012 seems to want a DESTROY method</p> <h3>exists</h3>
<p>Determine parameter existence.</p> <h3>get</h3>
<p>Wrapper for get_param</p> <h3>get_param</h3>
<p>Get value of config param provided in the argument.</p> <h3>get_param_metadata</h3>
<p>Routine to provide access not only to the value, but also to the metadata (file and line number where parameter was defined) associated with a given parameter.</p>
<p>Takes: parameter name. Returns: reference to the hash associated with the given parameter, or undef if no parameter found.</p> <h3>set</h3>
<p>Use this function to set new params (meta/core/site) or change existing ones (meta only). Takes two arguments: parameter name and new value. Returns a status object.</p>
