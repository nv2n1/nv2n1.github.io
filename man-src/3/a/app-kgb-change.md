---
title: "App::KGB::Change(3)"
name: "app-kgb-change"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-change/"
description: "App::KGB::Change – a single file change"
---

<p>App::KGB::Change – a single file change</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = App::KGB::Change-&gt;new(
        { action =&gt; "M", prop_change =&gt; 1, path =&gt; "/there" } );
    print $c;
    my $c = App::KGB::Change-&gt;new("(M+)/there");</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Change</b> encapsulates a single path change from a given change set (or commit).</p>
<p><b>App::KGB::Change</b> overloads the &quot;&quot; operator in order to provide a default string representation of changes.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>action</b> (<b>mandatory</b>)</dt> 
<dd>The action performed on the item. Possible values are:</dd>
</dl> <dl> 
<dt><b>M</b></dt> 
<dd>The path was modified.</dd> 
<dt><b>A</b></dt> 
<dd>The path was added.</dd> 
<dt><b>D</b></dt> 
<dd>The path was deleted.</dd> 
<dt><b>R</b></dt> 
<dd>The path was replaced.</dd>
</dl> 
<dl> 
<dt>path (<b>mandatory</b>)</dt> 
<dd>The path that was changed.</dd> 
<dt>prop_change</dt> 
<dd>Boolean. Indicated that some properties of the path, not the content were changed.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new ( { <i>initial values</i> } )</h3>
<p>More-or-less standard constructor.</p>
<p>It can take a hashref with keys all the field names (See ).</p>
<p>Or, it can take a single string, which is de-composed into components.</p>
<p>See for examples.</p> <h2>METHODS</h2>
<dl> 
<dt><b>as_string()</b></dt> 
<dd>Return a string representation of the change. Used by the &quot;&quot; overload. The resulting string is suitable for feeding the constructor if needed.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>detect_common_dir(&quot;changes&quot;)</dt> 
<dd>Given an arrayref of changes (instances of APP::KGB::Change), detects the longest path that is common to all of them. All the changes' paths are trimmed from the common part. <p>Example:</p>  <pre> foo/b
 foo/x
 foo/bar/a
    </pre> <p>would return 'foo' and the paths would be trimmed to</p>  <pre> b
 x
 bar/a
    </pre> </dd>
</dl>
