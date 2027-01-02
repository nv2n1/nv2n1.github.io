---
title: "JSON::Any(3)"
name: "json-any"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-any/"
description: "JSON::Any – (DEPRECATED) Wrapper Class for the various JSON classes"
---

<p>JSON::Any – (DEPRECATED) Wrapper Class for the various JSON classes</p> <h2>VERSION</h2>
<p>version 1.42</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Any;
    my $j = JSON::Any-&gt;new;
    my $json = $j-&gt;objToJson({foo=&gt;'bar', baz=&gt;'quux'});
    my $obj = $j-&gt;jsonToObj($json);</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to provide a coherent API to bring together the various JSON modules currently on CPAN. This module will allow you to code to any JSON API and have it work regardless of which JSON module is actually installed.</p>

<pre>    use JSON::Any;
    my $j = JSON::Any-&gt;new;
    $json = $j-&gt;objToJson({foo=&gt;'bar', baz=&gt;'quux'});
    $obj = $j-&gt;jsonToObj($json);
</pre>
<p>or</p>

<pre>    $json = $j-&gt;encode({foo=&gt;'bar', baz=&gt;'quux'});
    $obj = $j-&gt;decode($json);
</pre>
<p>or</p>

<pre>    $json = $j-&gt;Dump({foo=&gt;'bar', baz=&gt;'quux'});
    $obj = $j-&gt;Load($json);
</pre>
<p>or</p>

<pre>    $json = $j-&gt;to_json({foo=&gt;'bar', baz=&gt;'quux'});
    $obj = $j-&gt;from_json($json);
</pre>
<p>or without creating an object:</p>

<pre>    $json = JSON::Any-&gt;objToJson({foo=&gt;'bar', baz=&gt;'quux'});
    $obj = JSON::Any-&gt;jsonToObj($json);
</pre>
<p>On load, JSON::Any will find a valid JSON module in your @INC by looking for them in this order:</p>

<pre>    Cpanel::JSON::XS
    JSON::XS
    JSON::PP
    JSON
    JSON::DWIW
</pre>
<p>And loading the first one it finds.</p>
<p>You may change the order by specifying it on the &quot;use JSON::Any&quot; line:</p>

<pre>    use JSON::Any qw(DWIW XS CPANEL JSON PP);
</pre>
<p>Specifying an order that is missing modules will prevent those module from being used:</p>

<pre>    use JSON::Any qw(CPANEL PP); # same as JSON::MaybeXS
</pre>
<p>This will check in that order, and will never attempt to load JSON::XS, &quot;JSON&quot; in JSON.pm, or JSON::DWIW. This can also be set via the $ENV{JSON_ANY_ORDER} environment variable.</p>
<p>JSON::Syck has been deprecated by its author, but in the attempt to still stay relevant as a &quot;Compatibility Layer&quot; JSON::Any still supports it. This support however has been made optional starting with JSON::Any 1.19. In deference to a bug request starting with JSON.pm 1.20, JSON::Syck and other deprecated modules will still be installed, but only as a last resort and will now include a warning.</p>

<pre>    use JSON::Any qw(Syck XS JSON);
</pre>
<p>or</p>

<pre>    $ENV{JSON_ANY_ORDER} = 'Syck XS JSON';
</pre>
<p>At install time, JSON::Any will attempt to install JSON::PP as a reasonable fallback if you do not appear have <b>any</b> backends installed on your system.</p>
<p>WARNING: If you call JSON::Any with an empty list</p>

<pre>    use JSON::Any ();
</pre>
<p>It will skip the JSON package detection routines and will die loudly that it couldn't find a package.</p> <h2>DEPRECATION NOTICE</h2>
<p>The original need for JSON::Any has been solved (quite some time ago actually). If you're producing new code it is recommended to use JSON::MaybeXS which will optionally use Cpanel::JSON::XS for speed purposes.</p>
<p>JSON::Any will continue to be maintained for compatibility with existing code (as well as for rare cases where you want JSON::DWIW as a backend), but for new code you should strongly consider using JSON::MaybeXS instead.</p>
<p>For more information about the various options and which are preferred, see Matt Trout's analysis &lt;http://shadow.cat/blog/matt-s-trout/mstpan-7&gt;.</p> <h2>WARNING</h2>
<p>JSON::XS 3.0 or higher has a conflict with any version of JSON.pm less than 2.90 when you use JSON.pm's &quot;-support_by_pp&quot; option, which JSON::Any enables by default.</p>
<p>This situation should only come up with JSON::Any if you have JSON.pm 2.61 or lower <b>and</b> JSON::XS 3.0 or higher installed, and you use JSON.pm via &quot;use JSON::Any qw(JSON);&quot; or the &quot;JSON_ANY_ORDER&quot; environment variable.</p>
<p>If you run into an issue where you're getting recursive inheritance errors in a Types::Serialiser package, please try upgrading JSON.pm to 2.90 or higher.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Will take any of the parameters for the underlying system and pass them through. However these values don't map between JSON modules, so, from a portability standpoint this is really only helpful for those parameters that happen to have the same name.</p>
<p>The one parameter that is universally supported (to the extent that is supported by the underlying JSON modules) is &quot;utf8&quot;. When this parameter is enabled, all unicode strings in the input data structure will be preserved as such. Note that this is the <b>OPPOSITE</b> of the meaning of the underlying &quot;utf8&quot; option in many backends!</p>
<p>Also note that the &quot;allow_blessed&quot; parameter is recognised by all the modules that throw exceptions when a blessed reference is given them meaning that setting it to true works for all modules. Of course, that means that you cannot set it to false intentionally in order to always get such exceptions.</p>
<p>The actual output will vary, for example JSON will encode and decode unicode chars (the resulting JSON is not unicode) whereas JSON::XS will emit unicode JSON.</p> <h3>&quot;handlerType&quot;</h3>
<p>Takes no arguments, returns a string indicating which JSON Module is in use.</p> <h3>&quot;handler&quot;</h3>
<p>Takes no arguments, if called on an object returns the internal JSON::* object in use. Otherwise returns the JSON::* package we are using for class methods.</p> <h3>&quot;true&quot;</h3>
<p>Takes no arguments, returns the special value that the internal JSON object uses to map to a JSON &quot;true&quot; boolean.</p> <h3>&quot;false&quot;</h3>
<p>Takes no arguments, returns the special value that the internal JSON object uses to map to a JSON &quot;false&quot; boolean.</p> <h3>&quot;objToJson&quot;</h3>
<p>Takes a single argument, a hashref to be converted into JSON. It returns the JSON text in a scalar.</p> <h3>&quot;to_json&quot;</h3> <h3>&quot;Dump&quot;</h3> <h3>&quot;encode&quot;</h3>
<p>Aliases for &quot;objToJson&quot;, can be used interchangeably, regardless of the underlying JSON module.</p> <h3>&quot;jsonToObj&quot;</h3>
<p>Takes a single argument, a string of JSON text to be converted back into a hashref.</p> <h3>&quot;from_json&quot;</h3> <h3>&quot;Load&quot;</h3> <h3>&quot;decode&quot;</h3>
<p>Aliases for &quot;jsonToObj&quot;, can be used interchangeably, regardless of the underlying JSON module.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module came about after discussions on irc.perl.org about the fact that there were now six separate JSON perl modules with different interfaces.</p>
<p>In the spirit of Class::Any, JSON::Any was created with the considerable help of Matt 'mst' Trout.</p>
<p>Simon Wistow graciously supplied a patch for backwards compatibility with JSON::XS versions previous to 2.01.</p>
<p>San Dimas High School Football Rules!</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Any&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Any&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=JSON-Any&gt; (or bug-JSON-Any@rt.cpan.org &lt;mailto:bug-JSON-Any@rt.cpan.org&gt;).</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p> <h2>AUTHORS</h2>
<ul> <li>Chris Thompson &lt;cthom@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Robin Berjon &lt;robin@berjon.com&gt;</li> <li>Marc Mims &lt;marc@questright.com&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>Todd Rinaldo &lt;toddr@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Chris Thompson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
