---
title: "Importer(3)"
name: "importer"
section: "3"
letter: "i"
url: "/docs/linux/man/3-importer/"
description: "Importer – Alternative but compatible interface to modules that export symbols."
---

<p>Importer – Alternative but compatible interface to modules that export symbols.</p> <h2>DESCRIPTION</h2>
<p>This module acts as a layer between Exporter and modules which consume exports. It is feature-compatible with Exporter, plus some much needed extras. You can use this to import symbols from any exporter that follows Exporters specification. The exporter modules themselves do not need to use or inherit from the Exporter module, they just need to set @EXPORT and/or other variables.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Import defaults
    use Importer 'Some::Module';
    # Import a list
    use Importer 'Another::Module' =&gt; qw/foo bar baz/;
    # Import a specific version:
    use Importer 'That::Module' =&gt; '1.00';
    # Require a sepcific version of Importer
    use Importer 0.001, 'Foo::Bar' =&gt; qw/a b c/;
    foo()
    bar()
    baz()
    # Remove all subroutines imported by Importer
    no Importer;
    # Import symbols into variables
    my $croak = Importer-&gt;get_one(Carp =&gt; qw/croak/);
    $croak-&gt;("This will croak");
    my $CARP = Importer-&gt;get(Carp =&gt; qw/croak confess cluck/);
    $CARP-&gt;{croak}-&gt;("This will croak");
    $CARP-&gt;{cluck}-&gt;("This will cluck");
    $CARP-&gt;{confess}-&gt;("This will confess");</code></pre><h2>WHY?</h2>
<p>There was recently a discussion on p5p about adding features to Exporter. This conversation raised some significant concerns, those are listed here, in addition to others.</p>
<dl> 
<dt>The burden is on export consumers to specify a version of Exporter</dt> 
<dd>Adding a feature to Exporter means that any consumer module that relies on the new features must depend on a specific version of Exporter. This seems somewhat backwards since Exporter is used by the module you are importing from.</dd> 
<dt>Exporter.pm is really old/crazy code</dt> 
<dd>Not much more to say here. It is very old, it is very crazy, and if you break it you break EVERYTHING.</dd> 
<dt>Using a modules <b>import()</b> for exporting makes it hard to give it other purposes</dt> 
<dd>It is not unusual for a module to want to export symbols and provide import behaviors. It is also not unusual for a consumer to only want 1 or the other. Using this module you can import symbols without also getting the &quot;import()&quot; side effects. <p>In addition, moving forward, modules can specify exports and have a custom &quot;import()&quot; without conflating the two. A module can tell you to use Importer to get the symbols, and to use the module directly for behaviors. A module could also use Importer within its own &quot;import()&quot; method without the need to subclass Exporter, or bring in its &quot;import()&quot; method.</p> </dd> 
<dt>There are other exporter modules on cpan</dt> 
<dd>This module normally assumes an exporter uses Exporter, so it looks for the variables and methods Exporter expects. However, other exporters on cpan can override this using the &quot;IMPORTER_MENU()&quot; hook.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>This module aims for 100% compatibility with every feature of Exporter, plus added features such as import renaming.</p>
<p>If you find something that works differently, or not at all when compared to Exporter please report it as a bug, unless it is noted as an intentional feature (like import renaming).</p> <h2>IMPORT PARAMETERS</h2>
<pre>    use Importer $IMPORTER_VERSION, $FROM_MODULE, $FROM_MODULE_VERSION, \&amp;SET_SYMBOL, @SYMBOLS;
</pre>
<dl> 
<dt>$IMPORTER_VERSION (optional)</dt> 
<dd>If you provide a numeric argument as the first argument it will be treated as a version number. Importer will do a version check to make sure it is at least at the requested version.</dd> 
<dt>$FROM_MODULE (required)</dt> 
<dd>This is the only required argument. This is the name of the module to import symbols from.</dd> 
<dt>$FROM_MODULE_VERSION (optional)</dt> 
<dd>Any numeric argument following the $FROM_MODULE will be treated as a version check against $FROM_MODULE.</dd> 
<dt>\&amp;SET_SYMBOL (optional)</dt> 
<dd>Normally Importer will put the exports into your namespace. This is usually done via a more complex form of &quot;*name = $ref&quot;. If you do NOT want this to happen then you can provide a custom sub to handle the assignment. <p>This is an example that uses this feature to put all the exports into a lexical hash instead of modifying the namespace (This is how the &quot;get()&quot; method is implemented).</p>  <pre>    my %CARP;
    use Importer Carp =&gt; sub {
        my ($name, $ref) = @_;
        $CARP{$name} = $ref;
    };
    $CARP{cluck}-&gt;(&quot;This will cluck&quot;);
    $CARP{croak}-&gt;(&quot;This will croak&quot;);
    </pre> <p>The first two arguments to the custom sub are the name (no sigil), and the reference. The additional arguments are key/value pairs:</p>  <pre>    sub set_symbol {
        my ($name, $ref, %info) = @_;
    }
    </pre> </dd>
</dl> <dl> 
<dt>$info{from}</dt> 
<dd>Package the symbol comes from.</dd> 
<dt>$info{into}</dt> 
<dd>Package to which the symbol should be added.</dd> 
<dt>$info{sig}</dt> 
<dd>The sigil that should be used.</dd> 
<dt>$info{spec}</dt> 
<dd>Extra details.</dd> 
<dt>$info{symbol}</dt> 
<dd>The original symbol name (with sigil) from the original package.</dd>
</dl> 
<dl> 
<dt>@SYMBOLS (optional)</dt> 
<dd>Symbols you wish to import. If no symbols are specified then the defaults will be used. You may also specify tags using the ':' prefix.</dd>
</dl> <h2>SUPPORTED FEATURES</h2> <h3>TAGS</h3>
<p>You can define/import subsets of symbols using predefined tags.</p>

<pre>    use Importer 'Some::Thing' =&gt; ':tag';
</pre>
<p>Importer will automatically populate the &quot;:DEFAULT&quot; tag for you. Importer will also give you an &quot;:ALL&quot; tag with ALL exports so long as the exporter does not define a &quot;:ALL&quot; tag already.</p> <h3>/PATTERN/ or qr/PATTERN/</h3>
<p>You can import all symbols that match a pattern. The pattern can be supplied a string starting and ending with '/', or you can provide a &quot;qr/../&quot; reference.</p>

<pre>    use Importer 'Some::Thing' =&gt; '/oo/';
    use Importer 'Some::Thing' =&gt; qr/oo/;
</pre> <h3>EXCLUDING SYMBOLS</h3>
<p>You can exclude symbols by prefixing them with '!'.</p>

<pre>    use Importer 'Some::Thing'
        '!foo',         # Exclude one specific symbol
        '!/pattern/',   # Exclude all matching symbols
        '!' =&gt; qr/oo/,  # Exclude all that match the following arg
        '!:tag';        # Exclude all in tag
</pre> <h3>RENAMING SYMBOLS AT IMPORT</h3>
<p><i>This is a new feature,</i> Exporter <i>does not support this on its own.</i></p>
<p>You can rename symbols at import time using a specification hash following the import name:</p>

<pre>    use Importer 'Some::Thing' =&gt; (
        foo =&gt; { -as =&gt; 'my_foo' },
    );
</pre>
<p>You can also add a prefix and/or postfix:</p>

<pre>    use Importer 'Some::Thing' =&gt; (
        foo =&gt; { -prefix =&gt; 'my_' },
    );
</pre>
<p>Using this syntax to set prefix and/or postfix also works on tags and patterns that are specified for import, in which case the prefix/postfix is applied to all symbols from the tag/patterm.</p> <h3>CUSTOM EXPORT ASSIGNMENT</h3>
<p>This lets you provide an alternative to the &quot;*name = $ref&quot; export assignment. See the list of parameters to &quot;import()&quot;</p> <h3>UNIMPORTING</h3>
<p>See &quot;UNIMPORT PARAMETERS&quot;.</p> <h3>ANONYMOUS EXPORTS</h3>
<p>See &quot;%EXPORT_ANON&quot;.</p> <h3>GENERATED EXPORTS</h3>
<p>See &quot;%EXPORT_GEN&quot;.</p> <h2>UNIMPORT PARAMETERS</h2>
<pre>    no Importer;    # Remove all subs brought in with Importer
    no Importer qw/foo bar/;    # Remove only the specified subs
</pre>
<p><b>Only subs can be unimported</b>.</p>
<p><b>You can only unimport subs imported using Importer</b>.</p> <h2>SUPPORTED VARIABLES</h2> <h3>@EXPORT</h3>
<p>This is used exactly the way Exporter uses it.</p>
<p>List of symbols to export. Sigil is optional for subs. Symbols listed here are exported by default. If possible you should put symbols in @EXPORT_OK instead.</p>

<pre>    our @EXPORT = qw/foo bar &amp;baz $BAT/;
</pre> <h3>@EXPORT_OK</h3>
<p>This is used exactly the way Exporter uses it.</p>
<p>List of symbols that can be imported. Sigil is optional for subs. Symbols listed here are not exported by default. This is preferred over @EXPORT.</p>

<pre>    our @EXPORT_OK = qw/foo bar &amp;baz $BAT/;
</pre> <h3>%EXPORT_TAGS</h3>
<p>This module supports tags exactly the way Exporter does.</p>

<pre>    use Importer 'Some::Thing'  =&gt; ':DEFAULT';
    use Importer 'Other::Thing' =&gt; ':some_tag';
</pre>
<p>Tags can be specified this way:</p>

<pre>    our %EXPORT_TAGS = (
        oos =&gt; [qw/foo boo zoo/],
        ees =&gt; [qw/fee bee zee/],
    );
</pre> <h3>@EXPORT_FAIL</h3>
<p>This is used exactly the way Exporter uses it.</p>
<p>Use this to list subs that are not available on all platforms. If someone tries to import one of these, Importer will hit your &quot;$from-&gt;export_fail(@items)&quot; callback to try to resolve the issue. See Exporter for documentation of this feature.</p>

<pre>    our @EXPORT_FAIL = qw/maybe_bad/;
</pre> <h3>%EXPORT_ANON</h3>
<p>This is new to this module, Exporter does not support it.</p>
<p>This allows you to export symbols that are not actually in your package symbol table. The keys should be the symbol names, the values are the references for the symbols.</p>

<pre>    our %EXPORT_ANON = (
        '&amp;foo' =&gt; sub { 'foo' }
        '$foo' =&gt; \$foo,
        ...
    );
</pre> <h3>%EXPORT_GEN</h3>
<p>This is new to this module, Exporter does not support it.</p>
<p>This allows you to export symbols that are generated on export. The key should be the name of a symbol. The value should be a coderef that produces a reference that will be exported.</p>
<p>When the generators are called they will receive 2 arguments, the package the symbol is being exported into, and the symbol being imported (name may or may not include sigil for subs).</p>

<pre>    our %EXPORT_GEN = (
        '&amp;foo' =&gt; sub {
            my $from_package = shift;
            my ($into_package, $symbol_name) = @_;
            ...
            return sub { ... };
        },
        ...
    );
</pre> <h3>%EXPORT_MAGIC</h3>
<p>This is new to this module. Exporter does not support it.</p>
<p>This allows you to define custom actions to run AFTER an export has been injected into the consumers namespace. This is a good place to enable parser hooks like with Devel::Declare. These will NOT be run if a consumer uses a custom assignment callback.</p>

<pre>    our %EXPORT_MAGIC = (
        foo =&gt; sub {
            my $from = shift;    # Should be the package doing the exporting
            my %args = @_;
            my $into      = $args{into};         # Package symbol was exported into
            my $orig_name = $args{orig_name};    # Original name of the export (in the exporter)
            my $new_name  = $args{new_name};     # Name the symbol was imported as
            my $ref       = $args{ref};          # The reference to the symbol
            ...; # whatever you want, return is ignored.
        },
    );
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt>Importer-&gt;import($from)</dt> 
 
<dt>Importer-&gt;import($from, $version)</dt> 
 
<dt>Importer-&gt;import($from, @imports)</dt> 
 
<dt>Importer-&gt;import($from, $from_version, @imports)</dt> 
 
<dt>Importer-&gt;import($importer_version, $from, ...)</dt> 
<dd>This is the magic behind &quot;use Importer ...&quot;.</dd> 
<dt>Importer-&gt;import_into($from, $into, @imports)</dt> 
 
<dt>Importer-&gt;import_into($from, $level, @imports)</dt> 
<dd>You can use this to import symbols from $from into $into. $into may either be a package name, or a caller level to get the name from.</dd> 
<dt>Importer-&gt;<b>unimport()</b></dt> 
 
<dt>Importer-&gt;unimport(@sub_name)</dt> 
<dd>This is the magic behind &quot;no Importer ...&quot;.</dd> 
<dt>Importer-&gt;unimport_from($from, @sub_names)</dt> 
 
<dt>Importer-&gt;unimport_from($level, @sub_names)</dt> 
<dd>This lets you remove imported symbols from $from. $from my be a package name, or a caller level.</dd> 
<dt>my $exports = Importer-&gt;get($from, @imports)</dt> 
<dd>This returns hashref of &quot;{ $name =&gt; $ref }&quot; for all the specified imports. <p>$from should be the package from which to get the exports.</p> </dd> 
<dt>my @export_refs = Importer-&gt;get_list($from, @imports)</dt> 
<dd>This returns a list of references for each import specified. Only the export references are returned, the names are not. <p>$from should be the package from which to get the exports.</p> </dd> 
<dt>$export_ref = Importer-&gt;get_one($from, $import)</dt> 
<dd>This returns a single reference to a single export. If you provide multiple imports then only the LAST one will be used. <p>$from should be the package from which to get the exports.</p> </dd>
</dl> <h2>USING WITH OTHER EXPORTER IMPLEMENTATIONS</h2>
<p>If you want your module to work with Importer, but you use something other than Exporter to define your exports, you can make it work be defining the &quot;IMPORTER_MENU&quot; method in your package. As well other exporters can be updated to support Importer by putting this sub in your package. <b></b><b>IMPORTER_MENU()</b><b> must be defined in your package, not a base class!</b></p>

<pre>    sub IMPORTER_MENU {
        my $class = shift;
        my ($into, $caller) = @_;
        return (
            export       =&gt; \@EXPORT,          # Default exports
            export_ok    =&gt; \@EXPORT_OK,       # Other allowed exports
            export_tags  =&gt; \%EXPORT_TAGS,     # Define tags
            export_fail  =&gt; \@EXPORT_FAIL,     # For subs that may not always be available
            export_anon  =&gt; \%EXPORT_ANON,     # Anonymous symbols to export
            export_magic =&gt; \%EXPORT_MAGIC,    # Magic to apply after a symbol is exported
            generate   =&gt; \&amp;GENERATE,          # Sub to generate dynamic exports
                                               # OR
            export_gen =&gt; \%EXPORT_GEN,        # Hash of builders, key is symbol
                                               # name, value is sub that generates
                                               # the symbol ref.
        );
    }
    sub GENERATE {
        my ($symbol) = @_;
        ...
        return $ref;
    }
</pre>
<p>All exports must be listed in either @EXPORT or @EXPORT_OK, or be keys in %EXPORT_GEN or %EXPORT_ANON to be allowed. 'export_tags', 'export_fail', 'export_anon', 'export_gen', and 'generate' are optional. You cannot combine 'generate' and 'export_gen'.</p>
<p><b>Note:</b> If your GENERATE sub needs the $class, $into, or $caller then your &quot;IMPORTER_MENU()&quot; method will need to build an anonymous sub that closes over them:</p>

<pre>    sub IMPORTER_MENU {
        my $class = shift;
        my ($into, $caller) = @_;
        return (
            ...
            generate =&gt; sub { $class-&gt;GENERATE($into, $caller, @_) },
        );
    }
</pre> <h2>OO Interface</h2>
<pre>    use Importer;
    my $imp = Importer-&gt;new(from =&gt; 'Some::Exporter');
    $imp-&gt;do_import('Destination::Package');
    $imp-&gt;do_import('Another::Destination', @symbols);
</pre>
<p>Or, maybe more useful:</p>

<pre>    my $imp = Importer-&gt;new(from =&gt; 'Carp');
    my $croak = $imp-&gt;get_one('croak');
    $croak-&gt;(&quot;This will croak&quot;);
</pre> <h3>OBJECT CONSTRUCTION</h3>
<dl> 
<dt>$imp = Importer-&gt;new(from =&gt; 'Some::Exporter')</dt> 
 
<dt>$imp = Importer-&gt;new(from =&gt; 'Some::Exporter', caller =&gt; [$package, $file, $line])</dt> 
<dd>This is how you create a new Importer instance. &quot;from =&gt; 'Some::Exporter'&quot; is the only required argument. You may also specify the &quot;caller =&gt; [...]&quot; arrayref, which will be used only for error reporting. If you do not specify a caller then Importer will attempt to find the caller dynamically every time it needs it (this is slow and expensive, but necessary if you intend to re-use the object.)</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt>$imp-&gt;do_import($into)</dt> 
 
<dt>$imp-&gt;do_import($into, @symbols)</dt> 
<dd>This will import from the objects &quot;from&quot; package into the $into package. You can provide a list of @symbols, or you can leave it empty for the defaults.</dd> 
<dt>$imp-&gt;<b>do_unimport()</b></dt> 
 
<dt>$imp-&gt;do_unimport(@symbols)</dt> 
<dd>This will remove imported symbols from the objects &quot;from&quot; package. If you specify a list of @symbols then only the specified symbols will be removed, otherwise all symbols imported using Importer will be removed. <p><b>Note:</b> Please be aware of the difference between &quot;do_import()&quot; and &quot;do_unimport()&quot;. For import 'from' us used as the origin, in unimport it is used as the target. This means you cannot re-use an instance to import and then unimport.</p> </dd> 
<dt>($into, $versions, $exclude, $symbols, $set) = $imp-&gt;parse_args('Dest::Package')</dt> 
 
<dt>($into, $versions, $exclude, $symbols, $set) = $imp-&gt;parse_args('Dest::Package', @symbols)</dt> 
<dd>This parses arguments. The first argument must be the destination package. Other arguments can be a mix of symbol names, tags, patterns, version numbers, and exclusions.</dd> 
<dt>$caller_ref = $imp-&gt;<b>get_caller()</b></dt> 
<dd>This will find the caller. This is mainly used for error reporting. IF the object was constructed with a caller then that is what is returned, otherwise this will scan the stack looking for the first call that does not originate from a package that ISA Importer.</dd> 
<dt>$imp-&gt;carp($warning)</dt> 
<dd>Warn at the callers level.</dd> 
<dt>$imp-&gt;croak($exception)</dt> 
<dd>Die at the callers level.</dd> 
<dt>$from_package = $imp-&gt;<b>from()</b></dt> 
<dd>Get the &quot;from&quot; package that was specified at construction.</dd> 
<dt>$file = $imp-&gt;<b>from_file()</b></dt> 
<dd>Get the filename for the &quot;from&quot; package.</dd> 
<dt>$imp-&gt;<b>load_from()</b></dt> 
<dd>This will load the &quot;from&quot; package if it has not been loaded already. This uses some magic to ensure errors in the load process are reported to the &quot;caller&quot;.</dd> 
<dt>$menu_hr = $imp-&gt;menu($into)</dt> 
<dd>Get the export menu built from, or provided by the &quot;from&quot; package. This is cached after the first time it is called. Use &quot;$imp-&gt;reload_menu()&quot; to refresh it. <p>The menu structure looks like this:</p>  <pre>    $menu = {
        # every valid export has a key in the lookup hashref, value is always
        # 1, key always includes the sigil
        lookup =&gt; {'&amp;symbol_a' =&gt; 1, '$symbol_b' =&gt; 1, ...},
        # most exports are listed here, symbol name with sigil is key, value is
        # a reference to the symbol. If a symbol is missing it may be generated.
        exports =&gt; {'&amp;symbol_a' =&gt; \&amp;symbol_a, '$symbol_b' =&gt; \$symbol_b, ...},
        # Hashref of tags, tag name (without ':' prefix) is key, value is an
        # arrayref of symbol names, subs may have a sigil, but are not required
        # to.
        tags =&gt; { DEFAULT =&gt; [...], foo =&gt; [...], ... },
        # Magic to apply
        magic =&gt; { foo =&gt; sub { ... }, ... },
        # This is a hashref just like 'lookup'. Keys are symbols which may not
        # always be available. If there are no symbols in this category then
        # the value of the 'fail' key will be undef instead of a hashref.
        fail =&gt; { '&amp;iffy_symbol' =&gt; 1, '\&amp;only_on_linux' =&gt; 1 },
        # OR fail =&gt; undef,
        # If present, this subroutine knows how to generate references for the
        # symbols listed in 'lookup', but missing from 'exports'. References
        # this returns are NEVER cached.
        generate =&gt; sub { my $sym_name = shift; ...; return $symbol_ref },
    };
    </pre> </dd> 
<dt>$imp-&gt;reload_menu($into)</dt> 
<dd>This will reload the export menu from the &quot;from&quot; package.</dd> 
<dt>my $exports = $imp-&gt;get(@imports)</dt> 
<dd>This returns hashref of &quot;{ $name =&gt; $ref }&quot; for all the specified imports.</dd> 
<dt>my @export_refs = $imp-&gt;get_list(@imports)</dt> 
<dd>This returns a list of references for each import specified. Only the export references are returned, the names are not.</dd> 
<dt>$export_ref = $imp-&gt;get_one($import)</dt> 
<dd>This returns a single reference to a single export. If you provide multiple imports then only the LAST one will be used.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>These can be imported:</p>

<pre>    use Importer 'Importer' =&gt; qw/import optimal_import/;
</pre>
<dl> 
<dt>$bool = optimal_import($from, $into, \@caller, @imports)</dt> 
<dd>This function will attempt to import @imports from the $from package into the $into package. @caller needs to have a package name, filename, and line number. If this function fails then no exporting will actually happen. <p>If the import is successful this will return true.</p> <p>If the import is unsuccessful this will return false, and no modifications to the symbol table will occur.</p> </dd> 
<dt>$class-&gt;import(@imports)</dt> 
<dd>If you write class intended to be used with Importer, but also need to provide a legacy &quot;import()&quot; method for direct consumers of your class, you can import this &quot;import()&quot; method.  <pre>    package My::Exporter;
    # This will give you 'import()' much like 'use base &quot;Exporter&quot;;'
    use Importer 'Importer' =&gt; qw/import/;
    ...
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Importer can be found at &lt;http://github.com/exodist/Importer&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2015 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
