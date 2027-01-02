---
title: "Dist::Zilla::Role::MetaProvider::Provider(3)"
name: "dist-zilla-role-metaprovider-provider"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-metaprovider-provider/"
description: "Dist::Zilla::Role::MetaProvider::Provider – A Role for Metadata providers specific to the 'provider' key."
---

<p>Dist::Zilla::Role::MetaProvider::Provider – A Role for Metadata providers specific to the 'provider' key.</p> <h2>VERSION</h2>
<p>version 2.002004</p> <h2>PUBLIC METHODS</h2> <h3>&quot;metadata&quot;</h3>
<p>Fulfills the requirement of Dist::Zilla::Role::MetaProvider by processing results returned from &quot;$self-&gt;provides&quot;.</p> <h2>ATTRIBUTES / PARAMETERS</h2> <h3>&quot;inherit_version&quot;</h3>
<p>This dictates how to report versions.</p>
<p><i>values</i></p>
<ul> <li>Set to &quot;1&quot; <b>[default]</b> The version defined by Dist::Zilla is the authority, and all versions discovered in packages are ignored.</li> <li>Set to &quot;0&quot; The version defined in the discovered class is the authority, and it is copied to the provides metadata.</li>
</ul>
<p>( To use this feature in a performing class, see &quot;_resolve_version&quot; )</p> <h3>&quot;inherit_missing&quot;</h3>
<p>This dictates how to react when a class is discovered but a version is not specified.</p>
<p><i>values</i></p>
<ul> <li>Set to &quot;1&quot; <b>[default]</b> &quot;dist.ini&quot;'s version turns up in the final metadata.</li> <li>Set to &quot;0&quot;. A &quot;provide&quot; turns up in the final metadata without a version, which is permissible.</li>
</ul>
<p>( To use this feature in a performing class, see &quot;_resolve_version&quot; )</p> <h3>&quot;meta_noindex&quot;</h3>
<p>This dictates how to behave when a discovered class is also present in the &quot;no_index&quot; META field.</p>
<p><i>values</i></p>
<ul> <li>Set to &quot;0&quot; <b>[default]</b> <p>&quot;no_index&quot; META field will be ignored</p> </li> <li>Set to &quot;1&quot; <p>&quot;no_index&quot; META field will be recognised and things found in it will cause respective packages to not be provided in the metadata.</p> </li>
</ul> <h2>PERFORMS ROLES</h2> <h3>MetaProvider</h3>
<p>Dist::Zilla::Role::MetaProvider</p> <h2>REQUIRED METHODS FOR PERFORMING ROLES</h2> <h3>&quot;provides&quot;</h3>
<p>Must return an array full of Dist::Zilla::MetaProvides::ProvideRecord instances.</p> <h2>PRIVATE METHODS</h2> <h3>&quot;_resolve_version&quot;</h3>
<p>This is a utility method to make performing classes life easier in adhering to user requirements.</p>

<pre>    my $params  = {
        file =&gt; $somefile ,
        $self-&gt;_resolve_version( $version );
    }
</pre>
<p>is the suggested use.</p>
<p>Returns either an empty list, or a list with &quot;('version', $version )&quot;;</p>
<p>This is so &quot;{ version =&gt; undef }&quot; does not occur in the YAML.</p> <h3>&quot;_try_regen_metadata&quot;</h3>
<p>This is a nasty hack really, to work around the way &quot;Dist::Zilla&quot; handles metaproviders, which result in meta-data being inaccessible to metadata Plugins.</p>

<pre>  my $meta  = $object-&gt;_try_regen_metadata()
</pre>
<p>This at present returns metadata provided by &quot;MetaNoIndex&quot; ( if present ) but will be expanded as needed.</p>
<p>If you have a module you think should be in this list, contact me, or file a bug, I'll do my best ☺</p> <h3>&quot;_apply_meta_noindex&quot;</h3>
<p>This is a utility method to make performing classes life easier in skipping no_index entries.</p>

<pre>  my @filtered_provides = $self-&gt;_apply_meta_noindex( @provides )
</pre>
<p>is the suggested use.</p>
<p>Returns either an empty list, or a list of &quot;ProvideRecord&quot;'s</p> <h2>SEE ALSO</h2>
<ul> <li>Dist::Zilla::Role::MetaProvider</li> <li>Dist::Zilla::Plugin::MetaProvider</li> <li>Dist::Zilla::MetaProvides::ProvideRecord</li>
</ul> <h2>THANKS</h2>
<dl> 
<dt>•</dt> 
<dd>Thanks to David Golden ( xdg / DAGOLDEN ) for the suggestion of the no_index feature for compatibility with MetaNoIndex plugin.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
