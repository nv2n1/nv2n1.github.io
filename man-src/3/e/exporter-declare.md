---
title: "Exporter::Declare(3)"
name: "exporter-declare"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-declare/"
description: "Exporter::Declare – Exporting done right"
---

<p>Exporter::Declare – Exporting done right</p> <h2>DESCRIPTION</h2>
<p>Exporter::Declare is a meta-driven exporting tool. Exporter::Declare tries to adopt all the good features of other exporting tools, while throwing away horrible interfaces. Exporter::Declare also provides hooks that allow you to add options and arguments for import. Finally, Exporter::Declare's meta-driven system allows for top-notch introspection.</p> <h2>FEATURES</h2>
<dl> 
<dt>Declarative exporting (like Moose for exporting)</dt> 
 
<dt>Meta-driven for introspection</dt> 
 
<dt>Customizable <b>import()</b> method</dt> 
 
<dt>Export groups (tags)</dt> 
 
<dt>Export generators for subs and variables</dt> 
 
<dt>Clear and concise OO API</dt> 
 
<dt>Exports are blessed, allowing for more introspection</dt> 
 
<dt>Import syntax based off of Sub::Exporter</dt> 
 
<dt>Packages export aliases</dt> 

</dl> <h2>SYNOPSIS</h2>
<h3>EXPORTER</h3><pre><code>    package Some::Exporter;
    use Exporter::Declare;
    default_exports qw/ do_the_thing /;
    exports qw/ subA subB $SCALAR @ARRAY %HASH /;
    # Create a couple tags (import lists)
    export_tag subs =&gt; qw/ subA subB do_the_thing /;
    export_tag vars =&gt; qw/ $SCALAR @ARRAY %HASH /;
    # These are simple boolean options, pass '-optionA' to enable it.
    import_options   qw/ optionA optionB /;
    # These are options which slurp in the next argument as their value, pass
    # '-optionC' =&gt; 'foo' to give it a value.
    import_arguments qw/ optionC optionD /;
    export anon_export =&gt; sub { ... };
    export '@anon_var' =&gt; [...];
    default_export a_default =&gt; sub { 'default!' }
    our $X = "x";
    default_export '$X';
    my $iterator = 'a';
    gen_export unique_class_id =&gt; sub {
        my $current = $iterator++;
        return sub { $current };
    };
    gen_default_export '$my_letter' =&gt; sub {
        my $letter = $iterator++;
        return \$letter;
    };
    # You can create a function to mangle the arguments before they are
    # parsed into a Exporter::Declare::Spec object.
    sub alter_import_args {
       my ($class, $importer, $args) = @_;
       # fiddle with args before importing routines are called
       @$args = grep { !/^skip_/ } @$args
    }
    # There is no need to fiddle with import() or do any wrapping.
    # the $specs data structure means you generally do not need to parse
    # arguments yourself (but you can if you want using alter_import_args())
    # Change the spec object before export occurs
    sub before_import {
        my $class = shift;
        my ( $importer, $specs ) = @_;
        if ($specs-&gt;config-&gt;{optionA}) {
            # Modify $spec attributes accordingly
        }
    }
    # Use spec object after export occurs
    sub after_import {
        my $class = shift;
        my ( $importer, $specs ) = @_;
        do_option_a() if $specs-&gt;config-&gt;{optionA};
        do_option_c( $specs-&gt;config-&gt;{optionC} )
            if $specs-&gt;config-&gt;{optionC};
        print "-subs tag was used\n"
            if $specs-&gt;config-&gt;{subs};
        print "exported 'subA'\n"
            if $specs-&gt;exports-&gt;{subA};
    }
    ...</code></pre><h3>IMPORTER</h3><pre><code>    package Some::Importer;
    use Some::Exporter qw/ subA $SCALAR !%HASH /,
                        -default =&gt; { -prefix =&gt; 'my_' },
                        qw/ -optionA !-optionB /,
                        subB =&gt; { -as =&gt; 'sub_b' };
    subA();
    print $SCALAR;
    sub_b();
    my_do_the_thing();
    ...</code></pre><h2>IMPORT INTERFACE</h2>
<p>Importing from a package that uses Exporter::Declare will be familiar to anyone who has imported from modules before. Arguments are all assumed to be export names, unless prefixed with &quot;-&quot; or &quot;:&quot; In which case they may be a tag or an option. Exports without a sigil are assumed to be code exports, variable exports must be listed with their sigil.</p>
<p>Items prefixed with the &quot;!&quot; symbol are forcefully excluded, regardless of any listed item that may normally include them. Tags can also be excluded, this will effectively exclude everything in the tag.</p>
<p>Tags are simply lists of exports, the exporting class may define any number of tags. Exporter::Declare also has the concept of options, they have the same syntax as tags. Options may be boolean or argument based. Boolean options are actually 3 value, undef, false &quot;!&quot;, or true. Argument based options will grab the next value in the arguments list as their own, regardless of what type of value it is.</p>
<p>When you use the module, or call <b>import()</b>, all the arguments are transformed into an Exporter::Declare::Specs object. Arguments are parsed for you into a list of imports, and a configuration hash in which tags/options are keys. Tags are listed in the config hash as true, false, or undef depending on if they were included, negated, or unlisted. Boolean options will be treated in the same way as tags. Options that take arguments will have the argument as their value.</p> <h3>SELECTING ITEMS TO IMPORT</h3>
<p>Exports can be subs, or package variables (scalar, hash, array). For subs simply ask for the sub by name, you may optionally prefix the subs name with the sub sigil &quot;&amp;&quot;. For variables list the variable name along with its sigil &quot;$, %, or @&quot;.</p>

<pre>    use Some::Exporter qw/ somesub $somescalar %somehash @somearray /;
</pre> <h3>TAGS</h3>
<p>Every exporter automatically has the following 3 tags, in addition they may define any number of custom tags. Tags can be specified by their name prefixed by either &quot;-&quot; or &quot;:&quot;.</p>
<dl> 
<dt>-all</dt> 
<dd>This tag may be used to import everything the exporter provides.</dd> 
<dt>-default</dt> 
<dd>This tag is used to import the default items exported. This will be used when no argument is provided to import.</dd> 
<dt>-alias</dt> 
<dd>Every package has an alias that it can export. This is the last segment of the packages namespace. IE &quot;My::Long::Package::Name::Foo&quot; could export the &quot;Foo()&quot; function. These alias functions simply return the full package name as a string, in this case 'My::Long::Package::Name::Foo'. This is similar to aliased. <p>The -alias tag is a shortcut so that you do not need to think about what the alias name would be when adding it to the import arguments.</p>  <pre>    use My::Long::Package::Name::Foo -alias;
    my $foo = Foo()-&gt;new(...);
    </pre> </dd>
</dl> <h3>RENAMING IMPORTED ITEMS</h3>
<p>You can prefix, suffix, or completely rename the items you import. Whenever an item is followed by a hash in the import list, that hash will be used for configuration. Configuration items always start with a dash &quot;-&quot;.</p>
<p>The 3 available configuration options that effect import names are &quot;-prefix&quot;, &quot;-suffix&quot;, and &quot;-as&quot;. If &quot;-as&quot; is seen it will be used as is. If prefix or suffix are seen they will be attached to the original name (unless -as is present in which case they are ignored).</p>

<pre>    use Some::Exporter subA =&gt; { -as =&gt; 'DoThing' },
                       subB =&gt; { -prefix =&gt; 'my_', -suffix =&gt; '_ok' };
</pre>
<p>The example above will import &quot;subA()&quot; under the name &quot;DoThing()&quot;. It will also import &quot;subB()&quot; under the name &quot;my_subB_ok()&quot;.</p>
<p>You may als specify a prefix and/or suffix for tags. The following example will import all the default exports with 'my_' prefixed to each name.</p>

<pre>    use Some::Exporter -default =&gt; { -prefix =&gt; 'my_' };
</pre> <h3>OPTIONS</h3>
<p>Some exporters will recognise options. Options look just like tags, and are specified the same way. What options do, and how they effect things is exporter-dependant.</p>

<pre>    use Some::Exporter qw/ -optionA -optionB /;
</pre> <h3>ARGUMENTS</h3>
<p>Some options require an argument. These options are just like other tags/options except that the next item in the argument list is slurped in as the option value.</p>

<pre>    use Some::Exporter -ArgOption    =&gt; 'Value, not an export',
                       -ArgTakesHash =&gt; { ... };
</pre>
<p>Once again available options are exporter specific.</p> <h3>PROVIDING ARGUMENTS FOR GENERATED ITEMS</h3>
<p>Some items are generated at import time. These items may accept arguments. There are 3 ways to provide arguments, and they may all be mixed (though that is not recommended).</p>
<p>As a hash</p>

<pre>    use Some::Exporter generated =&gt; { key =&gt; 'val', ... };
</pre>
<p>As an array</p>

<pre>    use Some::Exporter generated =&gt; [ 'Arg1', 'Arg2', ... ];
</pre>
<p>As an array in a config hash</p>

<pre>    use Some::Exporter generated =&gt; { -as =&gt; 'my_gen', -args =&gt; [ 'arg1', ... ]};
</pre>
<p>You can use all three at once, but this is really a bad idea, documented for completeness:</p>

<pre>    use Some::Exporter generated =&gt; { -as =&gt; 'my_gen, key =&gt; 'value', -args =&gt; [ 'arg1', 'arg2' ]}
                       generated =&gt; [ 'arg3', 'arg4' ];
</pre>
<p>The example above will work fine, all the arguments will make it into the generator. The only valid reason for this to work is that you may provide arguments such as &quot;-prefix&quot; to a tag that brings in <b>generator()</b>, while also desiring to give arguments to <b>generator()</b> independently.</p> <h2>PRIMARY EXPORT API</h2>
<p>With the exception of <b>import()</b>, all the following work equally well as functions or class methods.</p>
<dl> 
<dt>import( @args )</dt> 
<dd>The <b>import()</b> class method. This turns the @args list into an Exporter::Declare::Specs object.</dd> 
<dt>exports( @add_items )</dt> 
<dd>Add items to be exported.</dd> 
<dt>@list = <b>exports()</b></dt> 
<dd>Retrieve list of exports.</dd> 
<dt>default_exports( @add_items )</dt> 
<dd>Add items to be exported, and add them to the -default tag.</dd> 
<dt>@list = <b>default_exports()</b></dt> 
<dd>List of exports in the -default tag</dd> 
<dt>import_options(@add_items)</dt> 
<dd>Specify boolean options that should be accepted at import time.</dd> 
<dt>import_arguments(@add_items)</dt> 
<dd>Specify options that should be accepted at import that take arguments.</dd> 
<dt>export_tag( $name, @add_items );</dt> 
<dd>Define an export tag, or add items to an existing tag.</dd>
</dl> <h2>EXTENDED EXPORT API</h2>
<p>These all work fine in function or method form, however the syntax sugar will only work in function form.</p>
<dl> 
<dt>reexport( $package )</dt> 
<dd>Make this exporter inherit all the exports and tags of $package. Works for Exporter::Declare or Exporter.pm based exporters. Re-Exporting of Sub::Exporter based classes is not currently supported.</dd> 
<dt>export_to( $package, @args )</dt> 
<dd>Export to the specified class.</dd> 
<dt>export( $name )</dt> 
 
<dt>export( $name, $ref )</dt> 
<dd>export is a keyword that lets you export any 1 item at a time. The item can be exported by name, or name + ref. When a ref is provided, the export is created, but there is no corresponding variable/sub in the packages namespace.</dd> 
<dt>default_export( $name )</dt> 
 
<dt>default_export( $name, $ref )</dt> 
 
<dt>gen_export( $name )</dt> 
 
<dt>gen_export( $name, $ref )</dt> 
 
<dt>gen_default_export( $name )</dt> 
 
<dt>gen_default_export( $name, $ref )</dt> 
<dd>These all act just like <b>export()</b>, except that they add subrefs as generators, and/or add exports to the -default tag.</dd>
</dl> <h2>MAGIC</h2>
<p>Please use Exporter::Declare::Magic directly from now on.</p> <h3>DEPRECATED USAGE OF MAGIC</h3>
<pre>    use Exporter::Declare '-magic';
</pre>
<p>This adds Devel::Declare magic to several functions. It also allows you to easily create or use parsers on your own exports. See Exporter::Declare::Magic for more details.</p>
<p>You can also provide import arguments to Devel::Declare::Magic</p>

<pre>    # Arguments to -magic must be in an arrayref, not a hashref.
    use Exporter::Declare -magic =&gt; [ '-default', '!export', -prefix =&gt; 'magic_' ];
</pre> <h2>INTERNAL API</h2>
<p>Exporter/Declare.pm does not have much logic to speak of. Rather Exporter::Declare is sugar on top of class meta data stored in Exporter::Declare::Meta objects. Arguments are parsed via Exporter::Declare::Specs, and also turned into objects. Even exports are blessed references to the exported item itself, and handle the injection on their own (See Exporter::Declare::Export).</p> <h2>META CLASS</h2>
<p>All exporters have a meta class, the only way to get the meta object is to call the <b>export_meta()</b> method on the class/object that is an exporter. Any class that uses Exporter::Declare gets this method, and a meta-object.</p> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Exporter-Declare is free software; Standard perl licence.</p>
<p>Exporter-Declare is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
