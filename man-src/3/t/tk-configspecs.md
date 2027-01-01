---
title: "Tk::ConfigSpecs(3)"
name: "tk-configspecs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-configspecs/"
description: "Tk::ConfigSpecs – Defining behaviour of 'configure' for composite widgets."
---

<p>Tk::ConfigSpecs – Defining behaviour of 'configure' for composite widgets.</p> <h2>SYNOPSIS</h2>
<pre><code>    sub Populate
    {
     my ($composite,$args) = @_;
     ...
     $composite-&gt;ConfigSpecs('-attribute' =&gt; [ where,dbName,dbClass,default ]);
     $composite-&gt;ConfigSpecs('-alias' =&gt; '-otherattribute');
     $composite-&gt;ConfigSpecs('DEFAULT' =&gt; [ where ]);
     $composite-&gt;ConfigSpecs($subwidget-&gt;ConfigSpecs);
     ...
    }
    $composite-&gt;configure(-attribute =&gt; value);</code></pre><h2>DESCRIPTION</h2>
<p>The aim is to make the composite widget configure method look as much like a regular Tk widget's configure as possible. (See Tk::options for a description of this behaviour.) To enable this the attributes that the composite as a whole accepts needs to be defined.</p> <h3>Defining the ConfigSpecs for a class.</h3>
<p>Typically a widget will have one or more calls like the following</p>

<pre>    $composite-&gt;ConfigSpecs(-attribute =&gt; [where,dbName,dbClass,default]);
</pre>
<p>in its <b>Populate</b> method. When <b>ConfigSpecs</b> is called this way (with arguments) the arguments are used to construct or augment/replace a hash table for the widget. (More than one <i>-option</i>=&gt;<i>value</i> pair can be specified to a single call.)</p>
<p><b>dbName</b>, <b>dbClass</b> and default are only used by <b>ConfigDefault</b> described below, or to respond to 'inquiry' configure commands.</p>
<p>It may be either one of the values below, or a list of such values enclosed in <b>[]</b>.</p>
<p>The currently permitted values of <b>where</b> are:</p>
<dl> 
<dt><b>'ADVERTISED'</b></dt> 
<dd>Apply <b>configure</b> to <i>advertised</i> subwidgets.</dd> 
<dt><b>'DESCENDANTS'</b></dt> 
<dd>Apply <b>configure</b> recursively to all descendants.</dd> 
<dt><b>'CALLBACK'</b></dt> 
<dd>Setting the attribute does &quot;Tk::Callback-&gt;new($value)&quot; before storing in &quot;$composite-&gt;{Configure}{-attribute}&quot;. This is appropriate for &quot;-command =&gt; ...&quot; attributes that are handled by the composite and not forwarded to a subwidget. (E.g. <b>Tk::Tiler</b> has &quot;-yscrollcommand&quot; to allow it to have scrollbar attached.) <p>This may be the first of several 'validating' keywords (e.g. font, cursor, anchor etc.) that core Tk makes special for C code.</p> </dd> 
<dt><b>'CHILDREN'</b></dt> 
<dd>Apply <b>configure</b> to all children. (Children are the immediate descendants of a widget.)</dd> 
<dt><b>'METHOD'</b></dt> 
<dd>Call &quot;$cw-&gt;attribute(value)&quot; <p>This is the most general case. Simply have a method of the composite class with the same name as the attribute. The method may do any validation and have whatever side-effects you like. (It is probably worth 'queueing' using <b>afterIdle</b> for more complex side-effects.)</p> </dd> 
<dt><b>'PASSIVE'</b></dt> 
<dd>Simply store value in &quot;$composite-&gt;{Configure}{-attribute}&quot;. <p>This form is also a useful placeholder for attributes which you currently only handle at create time.</p> </dd> 
<dt><b>'SELF'</b></dt> 
<dd>Apply <b>configure</b> to the core widget (e.g. <b>Frame</b>) that is the basis of the composite. (This is the default behaviour for most attributes which makes a simple Frame behave the way you would expect.) Note that once you have specified <b>ConfigSpecs</b> for an attribute you must explicitly include 'SELF' in the list if you want the attribute to apply to the composite itself (this avoids nasty infinite recursion problems).</dd> 
<dt><b>$reference</b><b></b> (blessed)</dt> 
<dd>Call <b>$reference</b><b></b>-&gt;configure(-attribute =&gt; value) <p>A common case is where <b>$reference</b><b></b> is a subwidget.</p> <p>$reference may also be result of</p>  <pre>     Tk::Config-&gt;new(setmethod,getmethod,args,...);
    </pre> <p><b>Tk::Config</b> class is used to implement all the above keyword types. The class has &quot;configure&quot; and &quot;cget&quot; methods so allows higher level code to <i>always</i> just call one of those methods on an <i>object</i> of some kind.</p> </dd> 
<dt><b>hash reference</b></dt> 
<dd>Defining:  <pre>        $cw-&gt;ConfigSpecs(
                ...
                -option =&gt; [ { -optionX=&gt;$w1, -optionY=&gt;[$w2, $w3] },
                                dbname dbclass default ],
                ...
                );
    </pre> <p>So &quot;$cw-&gt;configure(-option =&gt; value)&quot; actually does</p>  <pre>        $w1-&gt;configure(-optionX =&gt; value);
        $w2-&gt;configure(-optionY =&gt; value);
        $w3-&gt;configure(-optionY =&gt; value);
    </pre> </dd> 
<dt><b>'otherstring'</b></dt> 
<dd>Call  <pre>    $composite-&gt;Subwidget('otherstring')-&gt;configure( -attribute =&gt; value );
    </pre> <p>While this is here for backward compatibility with Tk-b5, it is probably better just to use the subwidget reference directly. The only case for retaining this form is to allow an additional layer of abstraction - perhaps having a 'current' subwidget - this is unproven.</p> </dd> 
<dt><b>Aliases</b></dt> 
<dd>&quot;ConfigSpecs( -alias =&gt; '-otherattribute' )&quot; is used to make &quot;-alias&quot; equivalent to &quot;-otherattribute&quot;. For example the aliases  <pre>    -fg =&gt; '-foreground',
    -bg =&gt; '-background'
    </pre> <p>are provided automatically (if not already specified).</p> </dd>
</dl> <h3>Delegating all options of a widget class to a subwidget</h3>
<pre>    $composite-&gt;ConfigSpecs($subwidget-&gt;ConfigSpecs);
</pre>
<p>The above generates a list of <i>composite</i> ConfigSpecs arguments, one for each valid option in $subwidget's class, and delegates said option to $subwidget. See Tk::Widget and the <i>widget</i> method ConfigSpecs. Duplicating <i>composite</i> ConfigSpecs and <i>widget</i> ConfigSpecs keys will yield undefined results.</p> <h3>Default values</h3>
<p>When the <b>Populate</b> method returns <b>ConfigDefault</b> is called. This calls</p>

<pre>    $composite-&gt;ConfigSpecs;
</pre>
<p>(with no arguments) to return a reference to a hash. Entries in the hash take the form:</p>

<pre>    '-attribute' =&gt; [ where, dbName, dbClass, default ]
</pre>
<p><b>ConfigDefault</b> ignores 'where' completely (and also the DEFAULT entry) and checks the 'options' database on the widget's behalf, and if an entry is present matching dbName/dbClass</p>

<pre>    -attribute =&gt; value
</pre>
<p>is added to the list of options that <b>new</b> will eventually apply to the widget. Likewise if there is not a match and default is defined this default value will be added.</p>
<p>Alias entries in the hash are used to convert user-specified values for the alias into values for the real attribute.</p> <h3><b>New()-time configure</b></h3>
<p>Once control returns to <b>new</b>, the list of user-supplied options augmented by those from <b>ConfigDefault</b> are applied to the widget using the <b>configure</b> method below.</p>
<p>Widgets are most flexible and most Tk-like if they handle the majority of their attributes this way.</p> <h3>Configuring composites</h3>
<p>Once the above have occurred calls of the form:</p>

<pre>    $composite-&gt;configure( -attribute =&gt; value );
</pre>
<p>should behave like any other widget as far as end-user code is concerned. <b>configure</b> will be handled by <b>Tk::Derived::configure</b> as follows:</p>

<pre>    $composite-&gt;ConfigSpecs;
</pre>
<p>is called (with no arguments) to return a reference to a hash <b>-attribute</b> is looked up in this hash, if <b>-attribute</b> is not present in the hash then <b>'DEFAULT'</b> is looked for instead. (Aliases are tried as well and cause redirection to the aliased attribute). The result should be a reference to a list like:</p>

<pre>  [ where, dbName, dbClass, default ]
</pre>
<p>at this stage only <i>where</i> is of interest, it maps to a list of object references (maybe only one) foreach one</p>

<pre>   $object-&gt;configure( -attribute =&gt; value );
</pre>
<p>is <b>eval</b>ed.</p> <h3>Inquiring attributes of composites</h3>
<pre>   $composite-&gt;cget( '-attribute' );
</pre>
<p>This is handled by <b>Tk::Derived::cget</b> in a similar manner to configure. At present if <i>where</i> is a list of more than one object it is ignored completely and the &quot;cached&quot; value in</p>

<pre>   $composite-&gt;{Configure}{-attribute}.
</pre>
<p>is returned.</p> <h2>CAVEATS</h2>
<p>The &quot;-background&quot; and &quot;-foreground&quot; option values are automatically propagated down to all composite widget's children. This may be sometimes not desirable, especially if some subwidgets should use own color schemes, either by using explicit options or by option database definitions. If this is the case, then just add</p>

<pre>    -foreground =&gt; 'SELF',
    -background =&gt; 'SELF',
</pre>
<p>to &quot;ConfigSpecs&quot;.</p>
<p>It is the author's intention to port as many of the &quot;Tix&quot; composite widgets as make sense. The mechanism described above may have to evolve in order to make this possible, although now aliases are handled I think the above is sufficient.</p> <h2>SEE ALSO</h2>
<p>Tk::composite, Tk::options, Tk::Widget</p>
