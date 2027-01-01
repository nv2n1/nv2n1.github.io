---
title: "App::ClusterSSH::Base(3)"
name: "app-clusterssh-base"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-base/"
description: "App::ClusterSSH::Base – Base object to provide some utility functions on objects - should not be used directly"
---

<pre><code>    use base qw/ App::ClusterSSH::Base /;
    # in object new method
    sub new {
        ( $class, $arg_ref ) = @_;
        my $self = $class-&gt;SUPER::new($arg_ref);
        return $self;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Base object to provide some utility functions on objects - should not be used directly</p> <h2>METHODS</h2>
<p>These extra methods are provided on the object</p>
<dl> 
<dt>$obj = App::ClusterSSH::Base-&gt;new({ arg =&gt; val, });</dt> 
<dd>Creates object. In higher debug levels the args are printed out.</dd> 
<dt>$obj-&gt;id</dt> 
<dd>Return the unique id of the object for use in subclasses, such as  <pre>    $info_for{ $self-&gt;id } = $info
    </pre> </dd> 
<dt>$obj-&gt;<b>debug_level()</b>;</dt> 
<dd>Returns current debug level</dd> 
<dt>$obj-&gt;set_debug_level( n )</dt> 
<dd>Set debug level to 'n' for all child objects.</dd> 
<dt>$obj-&gt;debug($level, @text)</dt> 
<dd>Output @text on STDOUT if $level is the same or lower that debug_level</dd> 
<dt>$obj-&gt;set_lang</dt> 
<dd>Set the Locale::Maketext language. Defaults to 'en'. Expects the App::ClusterSSH/L10N/{lang}.pm module to exist and contain all relevant translations, else defaults to English.</dd> 
<dt>$obj-&gt;loc('text to translate [_1]')</dt> 
<dd>Using the App::ClusterSSH/L10N/{lang}.pm module convert the given text to appropriate language. See App::ClusterSSH::L10N for more details. Essentially a wrapper to maketext in Locale::Maketext</dd> 
<dt>$obj-&gt;stdout_output(@);</dt> 
<dd>Output text on STDOUT.</dd> 
<dt>$obj-&gt;parent;</dt> 
<dd>Returned the object that is the parent of this one, if it was set when the object was created</dd> 
<dt>%obj-&gt;options;</dt> 
<dd>Accessor to configured options, if it is set up by this point</dd> 
<dt>$obj-&gt;exit;</dt> 
<dd>Stub to allow program to exit neatly from wherever in the code</dd> 
<dt>$config = $obj-&gt;config;</dt> 
<dd>Returns whatever configuration object has been set up. Croaks if set_config hasnt been called</dd> 
<dt>$obj-&gt;set_config($config);</dt> 
<dd>Set the config to the given value - croaks if has already been called</dd> 
<dt>$sort = $obj-&gt;sort</dt> 
<dd>Code reference used to sort lists; if configured (and installed) use Sort;:Naturally, else use perl sort</dd> 
<dt>%results = $obj-&gt;load_file( filename =&gt; '/path/to/file', type =&gt; '(cluster|config}' )</dt> 
<dd>Load in the specified file and return a hash, parsing the file depending on wther it is a config file (key = value) or cluster file (key value)</dd>
</dl>
