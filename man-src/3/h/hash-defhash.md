---
title: "Hash::DefHash(3)"
name: "hash-defhash"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-defhash/"
description: "Hash::DefHash – Manipulate defhash"
---

<p>Hash::DefHash – Manipulate defhash</p> <h2>VERSION</h2>
<p>This document describes version 0.072 of Hash::DefHash (from Perl distribution Hash-DefHash), released on 2021-07-21.</p> <h2>SYNOPSIS</h2>
<pre><code> use Hash::DefHash; # imports defhash()
 # create a new defhash object, die when hash is invalid defhash
 $dh = Hash::DefHash-&gt;new;                        # creates an empty defhash
 $dh = Hash::DefHash-&gt;new({a=&gt;1});                # use the hashref
 $dh = Hash::DefHash-&gt;new({"contains space"=&gt;1}); # dies!
 # defhash() is a synonym for Hash::DefHash-&gt;new().
 $dh = defhash({foo=&gt;1});
 # return the original hash
 $hash = $dh-&gt;hash;
 # list properties
 @props = $dh-&gt;props;
 # list property names, values, and attributes, will return ($prop =&gt; $attrs,
 # ...). Property values will be put in $attrs with key "". For example:
 %content = DefHash::Hash-&gt;new({p1=&gt;1, "p1.a"=&gt;2, p2=&gt;3})-&gt;contents;
 # =&gt; (p1 =&gt; {""=&gt;1, a=&gt;2}, p2=&gt;3)
 # get property value, will die if property does not exist
 $propval = $dh-&gt;prop($prop);
 # like prop(), but will return undef if property does not exist
 $propval = $dh-&gt;get_prop($prop);
 # check whether property exists
 say "exists" if $dh-&gt;prop_exists($prop);
 # add a new property, will die if property already exists
 $dh-&gt;add_prop($prop, $propval);
 # add new property, or set value for existing property
 $oldpropval = $dh-&gt;set_prop($prop, $propval);
 # delete property, noop if property already does not exist. set $delattrs to
 # true to delete all property's attributes.
 $oldpropval = $dh-&gt;del_prop($prop, $delattrs);
 # delete all properties, set $delattrs to true to delete all properties's
 # attributes too.
 $dh-&gt;del_all_props($delattrs);
 # get property's attributes. to list defhash attributes, set $prop to undef or
 # ""
 %attrs = $dh-&gt;attrs($prop);
 # get attribute value, will die if attribute does not exist
 $attrval = $dh-&gt;attr($prop, $attr);
 # like attr(), but will return undef if attribute does not exist
 $attrval = $dh-&gt;get_attr($prop, $attr);
 # check whether an attribute exists
 @attrs = $dh-&gt;attr_exists($prop, $attr);
 # add attribute to a property, will die if attribute already exists
 $dh-&gt;add_attr($prop, $attr, $attrval);
 # add attribute to a property, or set value of existing attribute
 $oldatrrval = $dh-&gt;set_attr($prop, $attr, $attrval);
 # delete property's attribute, noop if attribute already does not exist
 $oldattrval = $dh-&gt;del_attr($prop, $attr, $attrval);
 # delete all attributes of a property
 $dh-&gt;del_all_attrs($prop);
 # get predefined properties
 say $dh-&gt;v;            # shortcut for $dh-&gt;get_prop('v')
 say $dh-&gt;default_lang; # shortcut for $dh-&gt;get_prop('default_lang')
 say $dh-&gt;name;         # shortcut for $dh-&gt;get_prop('name')
 say $dh-&gt;summary;      # shortcut for $dh-&gt;get_prop('summary')
 say $dh-&gt;description;  # shortcut for $dh-&gt;get_prop('description')
 say $dh-&gt;tags;         # shortcut for $dh-&gt;get_prop('tags')
 # get value in alternate languages
 $propval = $dh-&gt;get_prop_lang($prop, $lang);
 # get value in all available languages, result is a hash mapping lang =&gt; val
 %vals = $dh-&gt;get_prop_all_langs($prop);
 # set value for alternative language
 $oldpropval = $dh-&gt;set_prop_lang($prop, $lang, $propval);</code></pre><h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;sharyanto@cpan.org&gt;</p> <h2>FUNCTIONS</h2> <h3>defhash([ $hash ]) =&gt; OBJ</h3>
<p>Shortcut for &quot;Hash::DefHash-&gt;new($hash)&quot;. As a bonus, can also detect if $hash is already a defhash and returns it immediately instead of wrapping it again. Exported by default.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Usage:</p>

<pre> $dh = Hash::DefHash-&gt;new([ $hash ],[ %opts ]);
</pre>
<p>Constructor. Create a new Hash::DefHash object, which is a thin OO skin over the regular Perl hash. If $hash is not specified, a new anonymous hash is created.</p>
<p>Internally, the object contains a hash reference which contains reference to the hash (&quot;bless({hash=&gt;$orig_hash, ...}, 'Hash::DefHash')&quot;). It does not create a copy of the hash or bless the hash directly. Be careful not to assume that the two are the same!</p>
<p>Will check the keys of hash for invalid properties/attributes and will die if one is found, e.g..</p>

<pre> $dh = Hash::DefHash-&gt;new({&quot;contains space&quot; =&gt; 1}); # dies!
</pre>
<p>Known options:</p>
<ul> <li>check =&gt; BOOL (default: 1) <p>Whether to check that hash is a valid defhash. Will die if hash turns out to contain invalid keys/values.</p> </li> <li>parent =&gt; HASH/DEFHASH_OBJ <p>Set defhash's parent. Default language (&quot;default_lang&quot;) will follow parent's if unset in the current hash.</p> </li>
</ul> <h3>hash</h3>
<p>Usage:</p>

<pre> $hashref = $dh-&gt;hash;
</pre>
<p>Return the original hashref.</p> <h3>check</h3>
<p>Usage:</p>

<pre> $dh-&gt;check;
</pre> <h3>contents</h3>
<p>Usage:</p>

<pre> my %contents = $dh-&gt;contents;
</pre> <h3>default_lang</h3>
<p>Usage:</p>

<pre> $default_lang = $dh-&gt;default_lang;
</pre> <h3>props</h3>
<p>Usage:</p>

<pre> @props = $dh-&gt;props;
</pre>
<p>Return list of properties. Will ignore properties that begin with underscore, e.g.:</p>

<pre> $dh = defhash({a=&gt;1, _b=&gt;2});
 $dh-&gt;props;
</pre> <h3>prop</h3>
<p>Usage:</p>

<pre> $val = $dh-&gt;prop($prop [ , \%opts ]);
</pre>
<p>Get property value, will die if property does not exist.</p>
<p>Known options:</p>
<ul> <li>die <p>Bool. Default true. Whether to die when requested property is not found.</p> </li> <li>alt <p>Hashref.</p> </li> <li>mark_different_lang <p>Bool. Default false. If set to true, then when a requested property is found but differs (only) in the language it will be returned but with a mark. For example, with this defhash:</p>  <pre> {name=&gt;&quot;Chair&quot;, &quot;name.alt.lang.id_ID&quot;=&gt;&quot;Kursi&quot;}
    </pre> <p>then:</p>  <pre> $dh-&gt;prop(&quot;name&quot;, {lang=&gt;&quot;fr_FR&quot;});
    </pre> <p>will die. But:</p>  <pre> $dh-&gt;prop(&quot;name&quot;, {lang=&gt;&quot;fr_FR&quot;, mark_different_lang=&gt;1});
    </pre> <p>will return:</p>  <pre> &quot;{en_US Chair}&quot;
    </pre> <p>or:</p>  <pre> &quot;{id_ID Kursi}&quot;
    </pre> </li>
</ul> <h3>get_prop</h3>
<p>Usage:</p>

<pre> my $val = $dh-&gt;get_prop($prop [ , \%opts ]);
</pre>
<p>Like &quot;prop&quot;(), but will return undef if property does not exist.</p> <h3>prop_exists</h3>
<p>Usage:</p>

<pre> $exists = $dh-&gt;prop_exists;
</pre> <h3>add_prop</h3> <h3>set_prop</h3> <h3>del_prop</h3> <h3>del_all_props</h3> <h3>attrs</h3> <h3>attr</h3> <h3>get_attr</h3> <h3>attr_exists</h3> <h3>add_attr</h3> <h3>set_attr</h3> <h3>del_attr</h3> <h3>del_all_attrs</h3> <h3>defhash_v</h3> <h3>v</h3> <h3>name</h3> <h3>summary</h3> <h3>description</h3> <h3>tags</h3> <h3>get_prop_lang</h3>
<p>Usage:</p>

<pre> my $val = $dh-&gt;get_prop_lang($prop, $lang [ , \%opts ]);
</pre>
<p>This is just a special case for:</p>

<pre> $dh-&gt;prop($prop, {alt=&gt;{lang=&gt;$lang}, mark_different_lang=&gt;1, %opts});
</pre> <h3>get_prop_all_langs</h3> <h3>set_prop_lang</h3> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Hash-DefHash&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Hash-DefHash&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Hash-DefHash&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>DefHash specification</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021, 2020, 2018, 2016, 2015, 2014, 2012 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
