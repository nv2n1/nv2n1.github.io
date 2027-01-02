---
title: "Bread::Board::Container(3)"
name: "bread-board-container"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-container/"
description: "Bread::Board::Container – A container for services and other containers"
---

<p>Bread::Board::Container – A container for services and other containers</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bread::Board;
  my $c = container MCP =&gt; as {
      container Users =&gt; as {
          service flynn =&gt; ...;
          service bradley =&gt; ...;
          service dillinger =&gt; ...;
      };
      container Programs =&gt; as {
          container Rebels =&gt; as {
              service tron =&gt; ...;
              service yori =&gt; ...;
              alias flynn =&gt; '/Users/flynn';
          };
          # nested container
          container Slaves =&gt; as {
              service sark =&gt; ...;
              service crom =&gt; ...;
          };
      };
  };
  # OR directly...
  my $guardians =&gt; Bread::Board::Container-&gt;new( name =&gt; 'Guardians' );
  $guardians-&gt;add_service(
      Bread::Board::ConstructorInjection-&gt;new(
          name =&gt; 'dumont',
          ...,
      )
  );
  $c-&gt;get_sub_container('Programs')-&gt;add_sub_container($guardians);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the container for Bread::Board: a container is a thing that contains services and other containers. Each container and service has a name, so you end up with a tree of named nodes, just like files and directories in a filesystem: each item can be referenced using a path (see Bread::Board::Traversable for the details).</p> <h2>ATTRIBUTES</h2> <h3>&quot;name&quot;</h3>
<p>Read/write string, required. Every container needs a name, by which it can be referenced when fetching it.</p> <h3>&quot;services&quot;</h3>
<p>Hashref, constrained by &quot;Bread::Board::Container::ServiceList&quot;, mapping names to services directly contained in this container. Every service added here will have its &quot;parent&quot; set to this container.</p>
<p>You can pass an arrayref of services instead of a hashref, the keys will be the names of the services.</p>
<p>You should probably use &quot;add_service&quot; and &quot;get_service&quot; to manipulate this attribute, instead of modifying it directly.</p> <h3>&quot;sub_containers&quot;</h3>
<p>Hashref, constrained by &quot;Bread::Board::Container::SubContainerList&quot;, mapping names to containers directly contained in this container. Every container added here will have its &quot;parent&quot; set to this container.</p>
<p>You can pass an arrayref of containers instead of a hashref, the keys will be the names of the containers.</p>
<p>You should probably use &quot;add_sub_container&quot; and &quot;get_sub_container&quot; to manipulate this attribute, instead of modifying it directly.</p>
<p>Containers added here can either be normal Bread::Board::Container or Bread::Board::Container::Parameterized.</p> <h2>METHODS</h2> <h3>&quot;add_service&quot;</h3>
<pre>  $container-&gt;add_service($service);
</pre>
<p>Adds a service into the &quot;services&quot; map, using its name as the key.</p> <h3>&quot;get_service&quot;</h3>
<pre>  my $service = $container-&gt;get_service($name);
</pre>
<p>Returns a service by name, or &quot;undef&quot; if there's no such service in the &quot;services&quot; map.</p> <h3>&quot;has_service&quot;</h3>
<pre>  if ($container-&gt;has_service($name)) { ... }
</pre>
<p>Returns true if a service with the given name name exists in the &quot;services&quot; map, false otherwise.</p> <h3>&quot;has_services&quot;</h3>
<pre>  if ($container-&gt;has_services) { ... }
</pre>
<p>Returns true if the &quot;services&quot; map contains any services, false if it's empty.</p> <h3>&quot;get_service_list&quot;</h3>
<pre>  my @service_names = $container-&gt;get_service_list();
</pre>
<p>Returns the names off all services present in the &quot;services&quot; map.</p> <h3>&quot;add_sub_container&quot;</h3>
<pre>  $container-&gt;add_sub_container($container);
</pre>
<p>Adds a container into the &quot;sub_containers&quot; map, using its name as the key.</p> <h3>&quot;get_sub_container&quot;</h3>
<pre>  my $container = $container-&gt;get_sub_container($name);
</pre>
<p>Returns a container by name, or &quot;undef&quot; if there's no such container in the &quot;sub_containers&quot; map.</p> <h3>&quot;has_sub_container&quot;</h3>
<pre>  if ($container-&gt;has_sub_container($name)) { ... }
</pre>
<p>Returns true if a container with the given name name exists in the &quot;sub_containers&quot; map, false otherwise.</p> <h3>&quot;has_sub_containers&quot;</h3>
<pre>  if ($container-&gt;has_sub_containers) { ... }
</pre>
<p>Returns true if the &quot;sub_containers&quot; map contains any contains, false if it's empty.</p> <h3>&quot;get_sub_container_list&quot;</h3>
<pre>  my @container_names = $container-&gt;get_sub_container_list();
</pre>
<p>Returns the names off all containers present in the &quot;sub_containers&quot; map.</p> <h3>&quot;add_type_mapping_for&quot;</h3>
<pre>  $containers-&gt;add_type_mapping_for( $type_name, $service );
</pre>
<p>Adds a mapping from a Moose type to a service: whenever we try to &quot;resolve&quot; that type, we'll use that service to instantiate it.</p> <h3>&quot;get_type_mapping_for&quot;</h3>
<pre>  my $service = $container-&gt;get_type_mapping_for( $type_name );
</pre>
<p>Returns the service to use to instantiate the given type name.</p>
<p>Important: if a mapping for the exact type can't be found, but a mapping for a <i>subtype</i> of it can, you'll get the latter instead:</p>

<pre>  package Superclass { use Moose };
  package Subclass { use Moose; exends 'Superclass' };
  $c-&gt;add_type_mapping_for(
   'Subclass',
   Bread::Board::ConstructorInjection-&gt;new(name=&gt;'sc',class=&gt;'Subclass'),
 );
 my $o = $c-&gt;get_type_mapping_for('Superclass')-&gt;get;
</pre>
<p>$o is an instance of &quot;Subclass&quot;. If there are more than one sub-type mapped, you get a random one. This is probably a bad idea.</p> <h3>&quot;has_type_mapping_for&quot;</h3>
<pre>  if ($container-&gt;has_type_mapping_for( $type_name )) { ... }
</pre>
<p>Returns true if we have a service defined to instantiate the given type name, but see the note on &quot;get_type_mapping_for&quot; about subtype mapping.</p> <h3>&quot;resolve&quot;</h3>
<pre>  my $object = $container-&gt;resolve(service=&gt;$service_name);
  my $object = $container-&gt;resolve(service=&gt;$service_name,parameters=&gt;\%p);
</pre>
<p>When given a service name, this method will fetch the service, then call &quot;get&quot; on it, optionally passing the given parameters.</p>

<pre>  my $object = $container-&gt;resolve(type=&gt;$type);
  my $object = $container-&gt;resolve(type=&gt;$type,parameters=&gt;\%p);
</pre>
<p>When given a type name, this method will use &quot;get_type_mapping_for&quot; to get the service, then call &quot;get&quot; on it, optionally passing the given parameters. If the instance is not of the expected type, the method will die.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
