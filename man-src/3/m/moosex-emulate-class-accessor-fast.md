---
title: "MooseX::Emulate::Class::Accessor::Fast(3)"
name: "moosex-emulate-class-accessor-fast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-emulate-class-accessor-fast/"
description: "MooseX::Emulate::Class::Accessor::Fast – Emulate Class::Accessor::Fast behavior using Moose attributes"
---

<p>MooseX::Emulate::Class::Accessor::Fast – Emulate Class::Accessor::Fast behavior using Moose attributes</p> <h2>SYNOPSYS</h2>
<pre>    package MyClass;
    use Moose;
    with 'MooseX::Emulate::Class::Accessor::Fast';
    #fields with readers and writers
    __PACKAGE__-&gt;mk_accessors(qw/field1 field2/);
    #fields with readers only
    __PACKAGE__-&gt;mk_ro_accessors(qw/field3 field4/);
    #fields with writers only
    __PACKAGE__-&gt;mk_wo_accessors(qw/field5 field6/);
</pre> <h2>DESCRIPTION</h2>
<p>This module attempts to emulate the behavior of Class::Accessor::Fast as accurately as possible using the Moose attribute system. The public API of &quot;Class::Accessor::Fast&quot; is wholly supported, but the private methods are not. If you are only using the public methods (as you should) migration should be a matter of switching your &quot;use base&quot; line to a &quot;with&quot; line.</p>
<p>While I have attempted to emulate the behavior of Class::Accessor::Fast as closely as possible bugs may still be lurking in edge-cases.</p> <h2>BEHAVIOR</h2>
<p>Simple documentation is provided here for your convenience, but for more thorough documentation please see Class::Accessor::Fast and Class::Accessor.</p> <h3>A note about introspection</h3>
<p>Please note that, at this time, the &quot;is&quot; flag attribute is not being set. To determine the &quot;reader&quot; and &quot;writer&quot; methods using introspection in later versions of Class::MOP ( &gt; 0.38) please use the &quot;get_read_method&quot; and &quot;get_write_method&quot; methods in Class::MOP::Attribute. Example</p>

<pre>    # with Class::MOP &lt;= 0.38
    my $attr = $self-&gt;meta-&gt;find_attribute_by_name($field_name);
    my $reader_method = $attr-&gt;reader || $attr-&gt;accessor;
    my $writer_method = $attr-&gt;writer || $attr-&gt;accessor;
    # with Class::MOP &gt; 0.38
    my $attr = $self-&gt;meta-&gt;find_attribute_by_name($field_name);
    my $reader_method = $attr-&gt;get_read_method;
    my $writer_method = $attr-&gt;get_write_method;
</pre> <h2>METHODS</h2> <h3>BUILD $self %args</h3>
<p>Change the default Moose class building to emulate the behavior of C::A::F and store arguments in the instance hashref.</p> <h3>mk_accessors @field_names</h3>
<p>Create read-write accessors. An attribute named $field_name will be created. The name of the c&lt;reader&gt; and &quot;writer&quot; methods will be determined by the return value of &quot;accessor_name_for&quot; and &quot;mutator_name_for&quot;, which by default return the name passed unchanged. If the accessor and mutator names are equal the &quot;accessor&quot; attribute will be passes to Moose, otherwise the &quot;reader&quot; and &quot;writer&quot; attributes will be passed. Please see Class::MOP::Attribute for more information.</p> <h3>mk_ro_accessors @field_names</h3>
<p>Create read-only accessors.</p> <h3>mk_ro_accessors @field_names</h3>
<p>Create write-only accessors.</p> <h3>follow_best_practices</h3>
<p>Preface readers with 'get_' and writers with 'set_'. See original Class::Accessor documentation for more information.</p> <h3>mutator_name_for</h3> <h3>accessor_name_for</h3>
<p>See original Class::Accessor documentation for more information.</p> <h3>set</h3>
<p>See original Class::Accessor documentation for more information.</p> <h3>get</h3>
<p>See original Class::Accessor documentation for more information.</p> <h3>meta</h3>
<p>See Moose::Meta::Class.</p> <h2>SEE ALSO</h2>
<p>Moose, Moose::Meta::Attribute, Class::Accessor, Class::Accessor::Fast, Class::MOP::Attribute, MooseX::Adopt::Class::Accessor::Fast</p> <h2>AUTHORS</h2>
<p>Guillermo Roditi (groditi) &lt;groditi@cpan.org&gt;</p>
<p>With contributions from:</p>
<dl> 
<dt>Tomas Doran (t0m) &lt;bobtfish@bobtfish.net&gt;</dt> 
 
<dt>Florian Ragwitz (rafl) &lt;rafl@debian.org&gt;</dt> 

</dl> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
