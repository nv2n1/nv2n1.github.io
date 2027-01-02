---
title: "DBIx::Class::Manual::Component(3)"
name: "dbix-class-manual-component"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-component/"
description: "DBIx::Class::Manual::Component – Developing DBIx::Class Components"
---

<p>DBIx::Class::Manual::Component – Developing DBIx::Class Components</p> <h2>WHAT IS A COMPONENT</h2>
<p>A component is a module that can be added in to your DBIx::Class classes to provide extra functionality. A good example is the PK::Auto component which automatically retrieves primary keys that the database itself creates, after the insert has happened.</p> <h2>USING</h2>
<p>Components are loaded using the <b>load_components()</b> method within your DBIx::Class classes.</p>

<pre>  package My::Thing;
  use base qw( DBIx::Class::Core );
  __PACKAGE__-&gt;load_components(qw/InflateColumn::DateTime TimeStamp/);
</pre>
<p>Generally you do not want to specify the full package name of a component, instead take off the DBIx::Class:: part of it and just include the rest. If you do want to load a component outside of the normal namespace you can do so by prepending the component name with a +.</p>

<pre>  __PACKAGE__-&gt;load_components(qw/ +My::Component /);
</pre>
<p>Once a component is loaded all of its methods, or otherwise, that it provides will be available in your class.</p>
<p>The order in which is you load the components may be very important, depending on the component. If you are not sure, then read the docs for the components you are using and see if they mention anything about the order in which you should load them.</p> <h2>CREATING COMPONENTS</h2>
<p>Making your own component is very easy.</p>

<pre>  package DBIx::Class::MyComp;
  use base qw(DBIx::Class);
  # Create methods, accessors, load other components, etc.
  1;
</pre>
<p>When a component is loaded it is included in the calling class' inheritance chain using Class::C3. As well as providing custom utility methods, a component may also override methods provided by other core components, like DBIx::Class::Row and others. For example, you could override the insert and delete methods.</p>

<pre>  sub insert {
    my $self = shift;
    # Do stuff with $self, like set default values.
    return $self-&gt;next::method( @_ );
  }
  sub delete {
    my $self = shift;
    # Do stuff with $self.
    return $self-&gt;next::method( @_ );
  }
</pre>
<p>Now, the order that a component is loaded is very important. Components that are loaded first are the first ones in the inheritance stack. So, if you override <b>insert()</b> but the DBIx::Class::Row component is loaded first then your <b>insert()</b> will never be called, since the DBIx::Class::Row <b>insert()</b> will be called first. If you are unsure as to why a given method is not being called try printing out the current linearized MRO.</p>

<pre>  print join ', ' =&gt; mro::get_linear_isa('YourClass::Name');
</pre> <h2>EXISTING COMPONENTS</h2> <h3>Extra</h3>
<p>These components provide extra functionality beyond basic functionality that you can't live without.</p>
<p>DBIx::Class::CDBICompat - Class::DBI Compatibility layer.</p>
<p>DBIx::Class::FormTools - Build forms with multiple interconnected objects.</p>
<p>DBIx::Class::HTMLWidget - Like FromForm but with DBIx::Class and HTML::Widget.</p>
<p>DBIx::Class::Ordered - Modify the position of objects in an ordered list.</p>
<p>DBIx::Class::PK::Auto - Retrieve automatically created primary keys upon insert.</p>
<p>DBIx::Class::QueriesTime - Display the amount of time it takes to run queries.</p>
<p>DBIx::Class::RandomStringColumns - Declare virtual columns that return random strings.</p>
<p>DBIx::Class::UUIDColumns - Implicit UUID columns.</p>
<p>DBIx::Class::WebForm - CRUD methods.</p> <h3>Experimental</h3>
<p>These components are under development, their interfaces may change, they may not work, etc. So, use them if you want, but be warned.</p>
<p>DBIx::Class::Validation - Validate all data before submitting to your database.</p> <h3>Core</h3>
<p>These are the components that all, or nearly all, people will use without even knowing it. These components provide most of DBIx::Class' functionality.</p>
<p>DBIx::Class::Core - Loads various components that &quot;most people&quot; would want.</p>
<p>DBIx::Class::AccessorGroup - Lets you build groups of accessors.</p>
<p>DBIx::Class::DB - Non-recommended classdata schema component.</p>
<p>DBIx::Class::InflateColumn - Automatically create objects from column data.</p>
<p>DBIx::Class::PK - This class contains methods for handling primary keys and methods depending on them.</p>
<p>DBIx::Class::Relationship - Inter-table relationships.</p>
<p>DBIx::Class::ResultSourceProxy::Table - Provides a classdata table object and method proxies.</p>
<p>DBIx::Class::Row - Basic row methods.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Manual::Cookbook</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
