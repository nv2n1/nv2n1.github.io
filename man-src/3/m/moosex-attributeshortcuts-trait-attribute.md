---
title: "MooseX::AttributeShortcuts::Trait::Attribute(3)"
name: "moosex-attributeshortcuts-trait-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributeshortcuts-trait-attribute/"
description: "MooseX::AttributeShortcuts::Trait::Attribute – Shortcuts attribute trait proper"
---

<p>MooseX::AttributeShortcuts::Trait::Attribute – Shortcuts attribute trait proper</p> <h2>VERSION</h2>
<p>This document describes version 0.037 of MooseX::AttributeShortcuts::Trait::Attribute - released November 20, 2017 as part of MooseX-AttributeShortcuts.</p> <h2>DESCRIPTION</h2>
<p>This is the actual attribute trait that implements MooseX::AttributeShortcuts. You should consult that package's documentation for information on any of the new attribute options; we're mainly going to document the additional attributes, methods, and role parameters that this role provides.</p>
<p>All methods we include that chain off Moose's &quot;_process_options()&quot; are prefixed with &quot;_mxas_&quot; and generally are not documented in the POD; we document any internal methods of Moose::Meta::Attribute that we wrap or otherwise override we document here as well.</p> <h2>ROLE PARAMETERS</h2>
<p>Parameterized roles accept parameters that influence their construction. This role accepts the following parameters.</p> <h3>writer_prefix</h3> <h3>builder_prefix</h3> <h2>ATTRIBUTES</h2> <h3>constraint</h3>
<p>CodeRef, read-only.</p> <h3>original_isa</h3> <h3>trigger_method</h3>
<p>Contains the name of the method that will be invoked as a trigger.</p> <h2>BEFORE METHOD MODIFIERS</h2> <h3>_process_options</h3>
<p>Here we wrap <b>_process_options()</b> instead of the newer <b>_process_is_option()</b>, as that makes our life easier from a Moose 1.x/2.x compatibility perspective -- and that we're generally altering more than just the 'is' option at one time.</p> <h2>AROUND METHOD MODIFIERS</h2> <h3>_make_delegation_method</h3>
<p>Here we create and install any custom accessors that have been defined.</p> <h2>AFTER METHOD MODIFIERS</h2> <h3>attach_to_class</h3>
<p>We hijack attach_to_class in order to install our anon_builder, if we have one. Note that we don't go the normal associate_method/install_accessor/etc route as this is kinda... different. (That is, the builder is not an accessor of this attribute, and should not be installed as such.)</p> <h2>METHODS</h2> <h3>has_constraint</h3>
<p>Predicate for the &quot;constraint&quot; attribute.</p> <h3>has_original_isa</h3>
<p>Predicate for the &quot;original_isa&quot; attribute.</p> <h3>has_trigger_method</h3>
<p>Predicate for the &quot;trigger_method&quot; attribute.</p> <h3><b>builder_method_metaclass()</b></h3>
<p>Returns the metaclass we'll use to install a inline builder.</p> <h3>canonical_writer_prefix</h3>
<p>Returns the writer prefix; this is almost always &quot;set_&quot;.</p> <h3>canonical_builder_prefix</h3>
<p>Returns the builder prefix; this is almost always &quot;_build_&quot;.</p> <h2>PREFIXES</h2>
<p>We accept two parameters on the use of this module; they impact how builders and writers are named.</p> <h3>-writer_prefix</h3>
<pre>    use MooseX::::AttributeShortcuts -writer_prefix =&gt; 'prefix';
</pre>
<p>The default writer prefix is &quot;_set_&quot;. If you'd prefer it to be something else (say, &quot;_&quot;), this is where you'd do that.</p> <h3>-builder_prefix</h3>
<pre>    use MooseX::AttributeShortcuts -builder_prefix =&gt; 'prefix';
</pre>
<p>The default builder prefix is &quot;_build_&quot;, as this is what &quot;lazy_build&quot; in Moose does, and what people in general recognize as build methods.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>MooseX::AttributeShortcuts</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/moosex-attributeshortcuts/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2015, 2014, 2013, 2012, 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
