---
title: "MooseX::Storage(3)"
name: "moosex-storage"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-storage/"
description: "MooseX::Storage – A serialization framework for Moose classes"
---

<p>MooseX::Storage – A serialization framework for Moose classes</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  use MooseX::Storage;
  with Storage('format' =&gt; 'JSON', 'io' =&gt; 'File');
  has 'x' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  has 'y' =&gt; (is =&gt; 'rw', isa =&gt; 'Int');
  1;
  my $p = Point-&gt;new(x =&gt; 10, y =&gt; 10);
  ## methods to pack/unpack an
  ## object in perl data structures
  # pack the class into a hash
  $p-&gt;pack(); # { __CLASS__ =&gt; 'Point-0.01', x =&gt; 10, y =&gt; 10 }
  # unpack the hash into a class
  my $p2 = Point-&gt;unpack({ __CLASS__ =&gt; 'Point-0.01', x =&gt; 10, y =&gt; 10 });
  ## methods to freeze/thaw into
  ## a specified serialization format
  ## (in this case JSON)
  # pack the class into a JSON string
  $p-&gt;freeze(); # { "__CLASS__" : "Point-0.01", "x" : 10, "y" : 10 }
  # unpack the JSON string into a class
  my $p2 = Point-&gt;thaw('{ "__CLASS__" : "Point-0.01", "x" : 10, "y" : 10 }');
  ## methods to load/store a class
  ## on the file system
  $p-&gt;store('my_point.json');
  my $p2 = Point-&gt;load('my_point.json');</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::Storage is a serialization framework for Moose, it provides a very flexible and highly pluggable way to serialize Moose classes to a number of different formats and styles.</p> <h3>Levels of Serialization</h3>
<p>There are three levels to the serialization, each of which builds upon the other and each of which can be customized to the specific needs of your class.</p>
<dl> 
<dt><b>base</b></dt> 
<dd>The first (base) level is &quot;pack&quot; and &quot;unpack&quot;. In this level the class is serialized into a Perl HASH reference, it is tagged with the class name and each instance attribute is stored. Very simple. <p>This level is not optional, it is the bare minimum that MooseX::Storage provides and all other levels build on top of this.</p> <p>See MooseX::Storage::Basic for the fundamental implementation and options to &quot;pack&quot; and &quot;unpack&quot;</p> </dd> 
<dt><b>format</b></dt> 
<dd>The second (format) level is &quot;freeze&quot; and &quot;thaw&quot;. In this level the output of &quot;pack&quot; is sent to &quot;freeze&quot; or the output of &quot;thaw&quot; is sent to &quot;unpack&quot;. This levels primary role is to convert to and from the specific serialization format and Perl land. <p>This level is optional, if you don't want/need it, you don't have to have it. You can just use &quot;pack&quot;/&quot;unpack&quot; instead.</p> </dd> 
<dt><b>io</b></dt> 
<dd>The third (io) level is &quot;load&quot; and &quot;store&quot;. In this level we are reading and writing data to file/network/database/etc. <p>This level is also optional, in most cases it does require a &quot;format&quot; role to also be used, the exception being the &quot;StorableFile&quot; role.</p> </dd>
</dl> <h3>Behaviour modifiers</h3>
<p>The serialization behaviour can be changed by supplying &quot;traits&quot; to either the class or an individual attribute.</p>
<p>This can be done as follows:</p>

<pre>  use MooseX::Storage;
  # adjust behaviour for the entire class
  with Storage( traits =&gt; [Trait1, Trait2,...] );
  # adjust behaviour for an attribute
  has my_attr =&gt; (
    traits =&gt; [Trait1, Trait2, ...],
    ...
  );
</pre>
<p>The following <b>class traits</b> are currently bundled with MooseX::Storage:</p>
<dl> 
<dt>OnlyWhenBuilt</dt> 
<dd>Only attributes that have been built (i.e., where the predicate returns 'true') will be serialized. This avoids any potentially expensive computations. <p>See MooseX::Storage::Traits::OnlyWhenBuilt for details.</p> </dd> 
<dt>DisableCycleDetection</dt> 
<dd>Disables the default checks for circular references, which is necessary if you use such references in your serialisable objects. <p>See MooseX::Storage::Traits::DisableCycleDetection for details.</p> </dd>
</dl>
<p>The following <b>attribute traits</b> are currently bundled with MooseX::Storage:</p>
<dl> 
<dt>DoNotSerialize</dt> 
<dd>Skip serialization entirely for this attribute. <p>See MooseX::Storage::Meta::Attribute::Trait::DoNotSerialize for details.</p> </dd>
</dl> <h3>How we serialize</h3>
<p>There are always limits to any serialization framework -- there are just some things which are really difficult to serialize properly and some things which cannot be serialized at all.</p> <h3>What can be serialized?</h3>
<p>Currently only numbers, string, ARRAY refs, HASH refs and other MooseX::Storage-enabled objects are supported.</p>
<p>With Array and Hash references the first level down is inspected and any objects found are serialized/deserialized for you. We do not do this recursively by default, however this feature may become an option eventually.</p>
<p>The specific serialize/deserialize routine is determined by the Moose type constraint a specific attribute has. In most cases subtypes of the supported types are handled correctly, and there is a facility for adding handlers for custom types as well. This will get documented eventually, but it is currently still in development.</p> <h3>What can not be serialized?</h3>
<p>We do not support CODE references yet, but this support might be added in using B::Deparse or some other deep magic.</p>
<p>Scalar refs are not supported, mostly because there is no way to know if the value being referenced will be there when the object is inflated. I highly doubt will be ever support this in a general sense, but it would be possible to add this yourself for a small specific case.</p>
<p>Circular references are specifically disallowed, however if you break the cycles yourself then re-assemble them later you can get around this. The reason we disallow circular refs is because they are not always supported in all formats we use, and they tend to be very tricky to do for all possible cases. It is almost always something you want to have tight control over anyway.</p> <h2>CAVEAT</h2>
<p>This is <b>not</b> a persistence framework; changes to your object after you load or store it will not be reflected in the stored class.</p> <h2>EXPORTS</h2>
<dl> 
<dt><b>Storage (%options)</b></dt> 
<dd>This module will export the &quot;Storage&quot; method and can be used to load a specific set of MooseX::Storage roles to implement a specific combination of features. It is meant to make things easier, but it is by no means the only way. You can still compose your roles by hand if you like. <p>By default, options are assumed to be short forms. For example, this:</p>  <pre>  Storage(format =&gt; 'JSON');
    </pre> <p>...will result in looking for MooseX::Storage::Format::JSON. To use a role that is not under the default namespace prefix, start with an equal sign:</p>  <pre>  Storage(format =&gt; '=My::Private::JSONFormat');
    </pre> <p>To use a parameterized role (for which, see MooseX::Role::Parameterized) you can pass an arrayref of the role name (in short or long form, as above) and its parameters:</p>  <pre>  Storage(format =&gt; [ JSONpm =&gt; { json_opts =&gt; { pretty =&gt; 1 } } ]);
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>import</b></dt> 

</dl> <h3>Introspection</h3>
<dl> 
<dt><b>meta</b></dt> 

</dl> <h2>TODO</h2>
<p>This module needs docs and probably a Cookbook of some kind as well. This is an early release, so that is my excuse for now :)</p>
<p>For the time being, please read the tests and feel free to email me if you have any questions. This module can also be discussed on IRC in the #moose channel on irc.perl.org.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Storage&gt; (or bug-MooseX-Storage@rt.cpan.org &lt;mailto:bug-MooseX-Storage@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris.prather@iinteractive.com&gt;</li> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Jos Boumans &lt;jos@dwim.org&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Jonathan Yu &lt;frequency@cpan.org&gt;</li> <li>Dmitry Latin &lt;dim0xff@gmail.com&gt;</li> <li>Robert Boone &lt;robo4288@gmail.com&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Cory Watson &lt;gphat@Crankwizzah.local&gt;</li> <li>sillitoe &lt;ian@sillit.com&gt;</li> <li>Dan Brook &lt;dan@broquaint.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jason Pope &lt;cowholio4@gmail.com&gt;</li> <li>Johannes Plunien &lt;plu@pqpq.de&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
