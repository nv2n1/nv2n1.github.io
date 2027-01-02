---
title: "Exporter::Tidy(3)"
name: "exporter-tidy"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tidy/"
description: "Exporter::Tidy – Another way of exporting symbols"
---

<p>Exporter::Tidy – Another way of exporting symbols</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyModule::HTTP;
    use Exporter::Tidy
        default =&gt; [ qw(get) ],
        other   =&gt; [ qw(post head) ];
    use MyModule::HTTP qw(:all);
    use MyModule::HTTP qw(:default post);
    use MyModule::HTTP qw(post);
    use MyModule::HTTP _prefix =&gt; 'http_', qw(get post);
    use MyModule::HTTP qw(get post), _prefix =&gt; 'http_', qw(head);
    use MyModule::HTTP
        _prefix =&gt; 'foo', qw(get post),
        _prefix =&gt; 'bar', qw(get head);
    package MyModule::Foo;
    use Exporter::Tidy
        default =&gt; [ qw($foo $bar quux) ],
        _map    =&gt; {
            '$foo' =&gt; \$my_foo,
            '$bar' =&gt; \$my_bar,
            quux =&gt; sub { print "Hello, world!\n" }
        };
    package MyModule::Constants;
    use Exporter::Tidy
        default =&gt; [ qw(:all) ],
        _map =&gt; {
            FOO     =&gt; sub () { 1 },
            BAR     =&gt; sub () { 2 },
            OK      =&gt; sub () { 1 },
            FAILURE =&gt; sub () { 0 }
        };</code></pre><h2>DESCRIPTION</h2>
<p>This module serves as an easy, clean alternative to Exporter. Unlike Exporter, it is not subclassed, but it simply exports a custom <b>import()</b> into your namespace.</p>
<p>With Exporter::Tidy, you don't need to use any package global in your module. Even the subs you export can be lexically scoped.</p> <h3>use Exporter::Tidy LIST</h3>
<p>The list supplied to &quot;use Exporter::Tidy&quot; should be a key-value list. Each key serves as a tag, used to group exportable symbols. The values in this key-value list should be array references. There are a few special tags:</p>
<dl> 
<dt>all</dt> 
<dd>If you don't provide an &quot;all&quot; tag yourself, Tidy::Exporter will generate one for you. It will contain all exportable symbols.</dd> 
<dt>default</dt> 
<dd>The &quot;default&quot; tag will be used if the user supplies no list to the &quot;use&quot; statement.</dd> 
<dt>_map</dt> 
<dd>With _map you should not use an array reference, but a hash reference. Here, you can rewrite symbols to other names or even define one on the spot by using a reference. You can &quot;foo =&gt; 'bar'&quot; to export &quot;bar&quot; if &quot;foo&quot; is requested.</dd>
</dl> <h3>Exportable symbols</h3>
<p>Every symbol specified in a tag's array, or used as a key in _map's hash is exportable.</p> <h3>Symbol types</h3>
<p>You can export subs, scalars, arrays, hashes and typeglobs. Do not use an ampersand (&quot;&amp;&quot;) for subs. All other types must have the proper sigil.</p> <h3>Importing from a module that uses Exporter::Tidy</h3>
<p>You can use either a symbol name (without the sigil if it is a sub, or with the appropriate sigil if it is not), or a tag name prefixed with a colon. It is possible to import a symbol twice, but a symbol is never exported twice under the same name, so you can use tags that overlap. If you supply any list to the &quot;use&quot; statement, &quot;:default&quot; is no longer used if not specified explicitly.</p>
<p>To avoid name clashes, it is possible to have symbols prefixed. Supply &quot;_prefix&quot; followed by the prefix that you want. Multiple can be used.</p>

<pre>    use Some::Module qw(foo bar), _prefix =&gt; 'some_', qw(quux);
</pre>
<p>imports Some::Module::foo as foo, Some::Module::bar as bar, and Some::Module::quux as some_quux. See the SYNOPSIS for more examples.</p> <h2>COMPARISON</h2>
<p>Exporter::Tidy &quot;versus&quot; Exporter</p>
<p>These numbers are valid for my Linux system with Perl 5.8.0. Your mileage may vary.</p> <h3>Speed</h3>
<p>Exporting two symbols using no import list (@EXPORT and :default) is approximately 10% faster with Exporter. But if you use any tag explicitly, Exporter::Tidy is more than twice as fast (!) as Exporter.</p> <h3>Memory usage</h3>
<pre> perl -le'require X; print((split &quot; &quot;, `cat /proc/$$/stat`)[22])'
 No module       3022848
 Exporter::Tidy  3067904
 Exporter        3084288
 Exporter::Heavy 3174400
</pre>
<p>Exporter loads Exporter::Heavy automatically when needed. It is needed to support exporter tags, amongst other things. Exporter::Tidy has all functionality built into one module.</p>
<p>Both Exporter(::Heavy) and Exporter::Tidy delay loading Carp until it is needed.</p> <h3>Usage</h3>
<p>Exporter is subclassed and gets its information from package global variables like @EXPORT, @EXPORT_OK and %EXPORT_TAGS.</p>
<p>Exporter::Tidy exports an &quot;import&quot; method and gets its information from the &quot;use&quot; statement.</p> <h2>LICENSE</h2>
<p>This software may be redistributed under the terms of the GPL, LGPL, modified BSD, or Artistic license, or any of the other OSI approved licenses listed at http://www.opensource.org/licenses/alphabetical. Distribution is allowed under all of these licenses, or any smaller subset of multiple or just one of these licenses.</p>
<p>When using a packaged version, please refer to the package metadata to see under which license terms it was distributed. Alternatively, a distributor may choose to replace the LICENSE section of the documentation and/or include a LICENSE file to reflect the license(s) they chose to redistribute under.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Aristotle Pagaltzis for suggesting the name Exporter::Tidy.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@cpan.org&gt; &lt;http://juerd.nl/&gt;</p>
