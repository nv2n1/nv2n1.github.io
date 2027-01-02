---
title: "MooX::BuildArgsHooks(3)"
name: "moox-buildargshooks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-buildargshooks/"
description: "MooX::BuildArgsHooks – Structured BUILDARGS."
---

<p>MooX::BuildArgsHooks – Structured BUILDARGS.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moo;
    with 'MooX::BuildArgsHooks';
    
    has bar =&gt; (is=&gt;'ro');
    
    around NORMALIZE_BUILDARGS =&gt; sub{
        my ($orig, $class, @args) = @_;
        @args = $class-&gt;$orig( @args );
        return( bar=&gt;$args[0] ) if @args==1 and ref($args[0]) ne 'HASH';
        return @args;
    };
    
    around TRANSFORM_BUILDARGS =&gt; sub{
        my ($orig, $class, $args) = @_;
        $args = $class-&gt;$orig( $args );
        $args-&gt;{bar} = ($args-&gt;{bar}||0) + 10;
        return $args;
    };
    
    around FINALIZE_BUILDARGS =&gt; sub{
        my ($orig, $class, $args) = @_;
        $args = $class-&gt;$orig( $args );
        $args-&gt;{bar}++;
        return $args;
    };
    
    print Foo-&gt;new( 3 )-&gt;bar(); # 14</code></pre><h2>DESCRIPTION</h2>
<p>This module installs some hooks directly into Moo which allow for more fine-grained access to the phases of &quot;BUILDARGS&quot;. The reason this is important is because if you have various roles and classes modifying BUILDARGS you will often end up with weird behaviors depending on what order the various BUILDARGS wrappers are applied in. By breaking up argument processing into three steps (normalize, transform, and finalize) these conflicts are much less likely to arise.</p>
<p>To further avoid these kinds of issues, and this applies to any system where you would &quot;around&quot; methods from a consuming role or super class not just BUILDARGS, it is recommended that you implement your extensions via methods. This way if something inherits from your role or class they can treat your method as a hook. For example:</p>

<pre>    around TRANSFORM_BUILDARGS =&gt; sub{
        my ($class, $orig, $args) = @_;
        $args = $class-&gt;$orig( $args );
        return $class-&gt;TRANSFORM_FOO_BUILDARGS( $args );
    };
    
    sub TRANSFORM_FOO_BUILDARGS {
        my ($class, $args) = @_;
        $args-&gt;{bar} = ($args-&gt;{bar}||0) + 10;
        return $args;
    }
</pre>
<p>Then if some other code wishes to inject code before or after the &quot;Foo&quot; class transforming BUILDARGS they can do so at very specific points.</p> <h2>HOOKS</h2>
<p>A hook in the context of this module is just a method that has been declared in the inheritance hierarchy and is made available for consuming roles and classes to apply method modifiers to.</p> <h3>NORMALIZE_BUILDARGS</h3>
<pre>    around NORMALIZE_BUILDARGS =&gt; sub{
        my ($orig, $class, @args) = @_;
        # Make sure you let other normalizations happen.
        @args = $class-&gt;$orig( @args );
        # Do your normalization logic.
        ...
        return @args;
    };
</pre>
<p>Used to do some basic normalization of arguments from some custom format to a format acceptable to Moo (a hash or a hashref).</p>
<p>This is useful, for example, when you want to support single arguments. For example:</p>

<pre>    around NORMALIZE_BUILDARGS =&gt; sub{
        my ($orig, $class, @args) = @_;
        # If only one argument is passed in assume that it is
        # the value for the foo attribute.
        if (@args==1 and ref($args[0]) ne 'HASH') {
            @args = { foo =&gt; $args[0] };
        }
        @args = $class-&gt;$orig( @args );
        return @args;
    };
</pre>
<p>Or you could just use MooX::SingleArg.</p> <h3>TRANSFORM_BUILDARGS</h3>
<pre>    around TRANSFORM_BUILDARGS =&gt; sub{
        my ($orig, $class, $args) = @_;
        # Make sure you let any other transformations happen.
        $args = $class-&gt;$orig( $args );
        # Do your transformations.
        ...
        return $args;
    };
</pre>
<p>This hook is the workhorse where much of the &quot;BUILDARGS&quot; work typically happens. By the time this hook is called the arguments will always be in hashref form, not a list, and a hashref must be returned.</p> <h3>FINALIZE_BUILDARGS</h3>
<pre>    around FINAL_BUILDARGS =&gt; sub{
        my ($orig, $class, $args) = @_;
        # Let any other hooks have a turn.
        $args = $class-&gt;$orig( $args );
        # Do your finalization logic.
        ...
        return $args;
    };
</pre>
<p>This hook works just like &quot;TRANSFORM_BUILDARGS&quot; except that it happens after it and is meant to be used by hooks that are the last step in the argument building process and need access to the arguments after most all other steps have completed.</p> <h2>SEE ALSO</h2>
<ul> <li>MooX::BuildArgs</li> <li>MooX::MethodProxyArgs</li> <li>MooX::Rebuild</li> <li>MooX::SingleArg</li>
</ul> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in MooX::BuildArgs.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in MooX::BuildArgs.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in MooX::BuildArgs.</p>
