---
title: "Badger::Exporter(3)"
name: "badger-exporter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-exporter/"
description: "Badger::Exporter – symbol exporter"
---

<p>Badger::Exporter – symbol exporter</p> <h2>SYNOPSIS</h2>
<p>Defining a module subclassed from Badger::Exporter:</p><pre><code>    package Badger::AnyModule;
    use base 'Badger::Exporter';
    our ($WIZ, $BANG, @BING, %BONG);</code></pre><p>Specifying the exports using the all-in-one exports() method:</p><pre><code>    __PACKAGE__-&gt;exports(
        all  =&gt; '$WIZ $BANG',           # like Exporter's @EXPORT
        any  =&gt; '@BING %BONG',          # like @EXPORT_OK
        tags =&gt; {                       # like %EXPORT_TAGS
            foobar =&gt; 'foo bar',
        },
        hooks =&gt; {                      # custom hooks
            hello =&gt; sub {
                print "Hello World!\n"
            },
        },
        fail =&gt; sub {                   # handle unknown exports
            print "I'm sorry Dave, I can't do that.\n"
        },
        before =&gt; sub {                 # pre-import hook
            my ($class, $target, $symbols) = @_;
            print "This gets run before the import\n"
        },
        after =&gt; sub {                 # post-import hook
            my ($class, $target) = @_;
            print "This gets run after the import\n"
        },
    );</code></pre><p>Or individual export_XXX() methods:</p><pre><code>    # export all these symbols by default       # methods can take either
    __PACKAGE__-&gt;export_all(qw( $WIZ $BANG ));  # a list of symbols or a
    __PACKAGE__-&gt;export_all('$WIZ $BANG');      # space-delimited string
    # export these symbols if requested
    __PACKAGE__-&gt;export_any(qw( @BING %BONG )); # list
    __PACKAGE__-&gt;export_any('@BING %BONG');     # string
    # define sets of symbols for export
    __PACKAGE__-&gt;export_tags(
        set1 =&gt; [ qw( $WIZ $BANG ) ],           # list
        set2 =&gt; '@BING %BONG',                  # string
        set3 =&gt; 'foo bar',                      # string
        set4 =&gt; {                               # hash
            # use hash ref to define aliases for symbols
            foo =&gt; '&amp;the_foo_sub',
            bar =&gt; '&amp;the_bar_sub',
        },
    );
    # define hooks for import symbols
    __PACKAGE__-&gt;export_hooks(
        hello =&gt; sub {
            my ($class, $target, $symbol, $more_symbols) = @_;
            print $symbol, " ", shift(@$more_symbols), "\n";
        }
    );
    # define generic hooks to run before/after import
    __PACKAGE__-&gt;export_before(
        sub {
            my ($class, $target, $symbols) = @_;
            print "This gets run before the import\n"
        }
    );
    __PACKAGE__-&gt;export_after(
        sub {
            my ($class, $target) = @_;
            print "This gets run after the import\n"
        }
    );
    # define catch-all for any failed import symbols
    __PACKAGE__-&gt;export_fail(
        sub {
            my ($class, $target, $symbol, $more_symbols) = @_;
            warn "Cannot export $symbol from $class to $target\n";
        }
    );</code></pre><p>Using the module:</p><pre><code>    package main;
    # imports default items: $WIZ $BANG
    use Badger::AnyModule;
    # import specific items
    use Badger::AnyModule qw( $WIZ @BING );
    # import user-defined sets
    use Badger::AnyModule qw( :set1 :set3 );
    # specifying the :default set ($WIZ $BANG) and others
    use Badger::AnyModule qw( :default @BING );
    # importing all symbols using the :all set
    use Badger::AnyModule ':all';
    # specifying multiple symbols in a single string
    use Badger::AnyModule ':set1 $WIZ @BING';
    # triggering import hooks: prints "hello world\n";
    use Badger::AnyModule
        hello =&gt; 'world';
    # import hooks and other items
    use Badger::AnyModule
        hello =&gt; 'world',
        qw( @BING %BONG );
    # import fail hook gets called for any unknown symbols
    use Badger::AnyModule 'badger';
        # warns: Cannot export badger from Badger::AnyModule to main
    # imports indicates that all remaining arguments are symbols to
    # import, bypassing any hooks
    use Badger::AnyModule
        hello   =&gt; 'world'
        imports =&gt; qw( @BING %BONG );
    # import (singular) option indicates that the next item is an
    # import symbols (or multiple symbols in a single string) and
    # disables hooks for that item only.
    use Badger::AnyModule
        import =&gt; '@BING %BONG';</code></pre><h2>DESCRIPTION</h2>
<p>This module performs the same basic function as the &quot;Exporter&quot; module in that it exports symbols from one package namespace to another.</p>
<p>Howevever, unlike the &quot;Exporter&quot; module it also accounts for object inheritance. If your base class module defines a set of exportable symbols then any subclasses derived from it will also have that same set of symbols (and any others it adds) available for export.</p>
<p>It implements a number of methods that simplify the process of defining what symbols can be exported, and provides a convenient mechanism for handling special import flags.</p> <h2>METHODS</h2>
<p>These methods can be used to declare the symbols that a module exports.</p> <h3>exports(%exports)</h3>
<p>This all-in-one methods accepts a reference to a hash array, or a list of named parameters and forwards the arguments onto the relevant method(s).</p>

<pre>    __PACKAGE__-&gt;exports(
        all  =&gt; '$WIZ $BANG',           # like Exporter's @EXPORT
        any  =&gt; '@BING %BONG',          # like @EXPORT_OK
        tags =&gt; {                       # like %EXPORT_TAGS
            foobar =&gt; 'foo bar',
        },
        hooks =&gt; {                      # custom hooks
            hello =&gt; sub {
                print &quot;Hello World!\n&quot;
            },
        },
        fail =&gt; sub {                   # handle unknown exports
            print &quot;I'm sorry Dave, I can't do that.\n&quot;
        },
    );
</pre>
<p>Each key corresponds to one of the methods below, specified without the &quot;export_&quot; prefix. e.g. &quot;all&quot; for <b>export_all()</b>, &quot;any&quot; for <b>export_any()</b> and so on. The method is called with the corresponding value being passed as an argument.</p> <h3>export_all(@symbols)</h3>
<p>Adds all the symbols passed as arguments to the list of items that are exported by default. This is equivalent to setting the @EXPORT package variable when using the &quot;Exporter&quot; module.</p>

<pre>    __PACKAGE__-&gt;export_all('$WIZ $BANG');
</pre>
<p>Symbols can be specified as a a string of space-delimited tokens, as a list of items, or by reference to a list of items.</p>

<pre>    __PACKAGE__-&gt;export_all('$WIZ $BANG');          # string
    __PACKAGE__-&gt;export_all(qw( $WIZ $BANG ));      # list
    __PACKAGE__-&gt;export_all([qw( $WIZ $BANG )]);    # list ref
</pre>
<p>These symbols will be imported when the module is loaded.</p>

<pre>    use Badger::AnyModule;                  # import $WIZ and $BANG
</pre>
<p>This behaviour can be overridden by specifying an explicit list of imported symbols.</p>

<pre>    use Badger::AnyModule '$BANG';          # $BANG only
    use Badger::AnyModule '$BANG @BONG';    # $BANG and @BONG
</pre>
<p>If you specify a single string of items to export then it will be split on whitespace or a comma+whitespace combination of characters to extract multiple symbol names from the string. The following three examples all do the same thing. The last two are effectively identical in all but syntax.</p>

<pre>    use Badger::AnyModule '$BANG @BONG';    # single string
    use Badger::AnyModule '$BANG' '@BONG';  # two strings
    use Badger::AnyModule qw($BANG @BONG);  # same as above
</pre>
<p>Note that symbol splitting occurs when you specify a single string. If you specify multiple strings then none are split.</p>

<pre>    # this doesn't work
    use Badger::AnyModule '$WIZ' '$BANG $BONG';     # WRONG!
</pre>
<p>Specify an empty list of arguments if you don't want any symbols imported.</p>

<pre>    use Badger::AnyModule qw();             # imports nothing
</pre> <h3>export_any(@symbols)</h3>
<p>Adds all the symbols passed as arguments to the list of items that are exported on request. This is equivalent to setting the @EXPORT_OK package variable when using the &quot;Exporter&quot; module.</p>

<pre>    __PACKAGE__-&gt;export_any(qw( $WIZ $BANG ));
</pre>
<p>Symbols can be specified as a space-delimited string, a list, or by reference to a list, as per <b>export_all()</b>.</p>
<p>The symbols specified as arguments are imported when the module is loaded.</p>

<pre>    use Badger::AnyModule '$BANG';          # $BANG only
    use Badger::AnyModule '$BANG @BONG';    # $BANG and @BONG
    use Badger::AnyModule qw($BANG @BONG);  # $BANG and @BONG
</pre> <h3>export_tags(%tagsets)</h3>
<p>Define one or more sets of symbols. This is equivalent to setting the %EXPORT_TAGS package variable when using the &quot;Exporter&quot; module.</p>
<p>If a symbol appears in a tag set then it is assumed to be safe to export. You don't need to explicitly call <b>export_any()</b> because the <b>export_tags()</b> method does it for you.</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set1 =&gt; [ qw( $WIZ $BANG ) ],
        set2 =&gt; [ qw( @BING %BONG ) ],
        set3 =&gt; [ qw( foo bar ) ],
    );
</pre>
<p>The values in the hash array can be specified as references to lists, or space-delimited strings.</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set1 =&gt; '$WIZ $BANG',
        set2 =&gt; '@BING %BONG',
        set3 =&gt; 'foo bar',
    );
</pre>
<p>To load a set of symbols, specify the tag name with a '&quot;:&quot;' prefix.</p>

<pre>    use Badger::AnyModule ':set1';
    use Badger::AnyModule ':set1 :set2';
    use Badger::AnyModule qw(:set1 :set2);
</pre>
<p>The special '&quot;:all&quot;' set imports all symbols.</p>

<pre>    use Badger::AnyModule ':all';
</pre>
<p>The special '&quot;:default&quot;' set imports the default set of symbols.</p>

<pre>    use Badger::AnyModule ':default @BONG';
</pre>
<p>You can also use the export_tags() method to define a hash array mapping aliases to symbols.</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set4 =&gt; {
            # use hash ref to define aliases for symbols
            foo =&gt; '&amp;the_foo_sub',
            bar =&gt; '&amp;the_bar_sub',
        }
    );
</pre>
<p>When this tagset is imported, the symbols identified by the values in the hash reference (&amp;the_foo_sub and &amp;the_bar_sub) are exported into the caller's package as the symbols named in the corresponding keys.</p>

<pre>    use Badger::AnyModule ':set4';
    foo();    # Badger::AnyModule::the_foo_sub()
    bar();    # Badger::AnyModule::the_bar_sub()
</pre>
<p>When defining a tagset with a hash reference, you can provide direct references to subroutines instead of symbol names.</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set5 =&gt; {
            # use hash ref to define aliases for subroutines
            foo =&gt; \&amp;the_foo_sub,
            bar =&gt; \&amp;the_bar_sub,
        }
    );
</pre>
<p>You can also explicitly specify the package name for a symbol:</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set6 =&gt; {
            foo  =&gt; 'Badger::Example::One::foo',
            bar  =&gt; '&amp;Badger:Example::One::bar',
            '$X' =&gt; '$Badger::Example::Two:X',
            '$Y' =&gt; '$Badger::Example::Two:Y',
        }
    );
</pre>
<p>The &quot;Badger::Exporter&quot; module also recognises the &quot;=&quot; pseudo-sigil which can be used to define constant values.</p>

<pre>    __PACKAGE__-&gt;export_tags(
        set7 =&gt; {
            e   =&gt; '=2.718',
            pi  =&gt; '=3.142',
            phi =&gt; '=1.618',
        }
    );
</pre>
<p>When this tag set is imported, &quot;Badger::Exporter&quot; will define constant subroutines to represent the imported values.</p>

<pre>    use Badger::AnyModule ':set7';
    print e;            # 2.718
    print pi;           # 3.142
    print phi;          # 1.618
</pre> <h3>export_hooks(%hooks)</h3>
<p>Defines one or more handlers that are invoked when particular import symbols are specified.</p>

<pre>    __PACKAGE__-&gt;export_hooks(
        hello =&gt; sub {
            my ($class, $target, $symbol, $more_symbols) = @_;
            print $symbol, &quot; &quot;, shift(@$more_symbols), &quot;\n&quot;;
        }
    );
</pre>
<p>This would be used like so:</p>

<pre>    use Badger::AnyModule hello =&gt; 'world', qw( $WIZ $BANG );
</pre>
<p>The handler is passed four arguments. The first is the package name of the exporting class (e.g. &quot;Badger::AnyModule&quot;). The second argument is the package name of the target class which wants to import the symbol (e.g. &quot;main&quot;). The symbol itself ('&quot;hello&quot;' in this case) is passed as the third argument. The final argument is a reference to a list of remaining symbols (&quot;['world', '$WIZ', '$BANG']&quot;).</p>
<p>This example shifts off the next symbol ('&quot;world&quot;') and prints the message to the screen (for debugging purposes only - your handler will most likely do something more useful). The handler may remove any number of symbols from the $more_symbols list to indicate that they have been successfully handled. Any symbols left in the $more_symbols list will continue to be imported as usual.</p>
<p>You can also define export hooks as an array reference. The code reference should be the first item in the array. The second item is the number of arguments it expects. These will be shifted off the $more_symbols list (automatically raising an error if one or more values are missing or undefined) and passed as separate arguments to your handler. The $more_symbols reference will be passed as the final argument.</p>

<pre>    __PACKAGE__-&gt;export_hooks(
        example =&gt; [ \&amp;my_export_hook, 2 ],
    );
    sub my_export_hook {
        my ($self, $target, $symbol, $arg1, $arg2, $more_symbols) = @_;
        # your code...
    }
</pre>
<p>Hooks expressed this way will have closures created around them on demand by the <b>export_hook_generator()</b> method. Don't worry if that doesn't mean anything much to you. It simply means that we can delay doing any extra preparation work until we're sure that it's going to be used.</p> <h3>export_before(\&amp;handler)</h3>
<p>This method can be called to register a handler that will be called immediately before the exporter starts importing symbols. The handler is passed three arguments: the exporter class, the target class, and a reference to a list of symbols that are being imported. The handler can modify the list of symbols to change what does or doesn't get imported.</p>

<pre>    __PACKAGE__-&gt;export_before(
        sub {
            my ($class, $target, $symbols) = @_;
            print &quot;About to import symbols: &quot;, join(', ', @$symbols), &quot;\n&quot;;
        }
    );
</pre>
<p>Multiple handlers can be defined, either in the same class or inherited from base classes. Handlers defined in base classes are called before those in derived classes. Multiple handlers defined in the same class will be called in the order that they were defined in.</p> <h3>export_after(\&amp;handler)</h3>
<p>This method can be called to register a handler that will be called immediately after the exporter has finished importing symbols. The handler is passed two arguments: the exporter class and target class.</p>

<pre>    __PACKAGE__-&gt;export_after(
        sub {
            my ($class, $target) = @_;
            print &quot;Finished exporting\n&quot;;
        }
    );
</pre>
<p>Multiple handlers can be defined, as per <b>export_before()</b>.</p> <h3>export_fail(\&amp;handler)</h3>
<p>This method can be used to register a subroutine to handle any export failures. The arguments passed are as per <b>export_hooks()</b>. The method should return 1 to indicate that the symbol was handled without error, or 0 to indicate failure which is then reported in the usual way.</p>

<pre>    __PACKAGE__-&gt;export_fail(
        sub {
            my ($class, $target, $symbol, $more_symbols) = @_;
            if ($symbol eq 'badger') {
                print &quot;OK, we'll let you import a badger\n&quot;;
                return 1;
            }
            else {
                print &quot;You cannot import $symbol from $class into $target\n&quot;;
                return 0;
            }
        }
    );
</pre>
<p>An &quot;export_fail&quot; handler may also remove symbols from the $more_symbols list to indicate that they have been handled, as per export_hooks().</p> <h2>INTERNAL METHODS</h2>
<p>These methods are used internally to export symbols.</p> <h3>import(@symbols)</h3>
<p>This is the method automatically called by Perl when a module is loaded via &quot;use&quot;. It delegates to the <b>export()</b> method.</p> <h3>export($package,@symbols)</h3>
<p>This is the main method for exporting symbols.</p> <h3><b>exportables()</b></h3>
<p>This methods collects and collates the values of the various package variables that control the exporter (&quot;EXPORT_ALL&quot;, &quot;EXPORT_ANY&quot;, etc). It returns a reference to an array containing:</p>

<pre>    [\@all, \%any, \%tags, \%hooks, \@fails];
</pre>
<p>This array reference is cached in the &quot;EXPORTABLES&quot; package variable for future use.</p> <h3>export_symbol($package,$symbol,$coderef)</h3>
<p>This method can be used to install a code reference as a symbol in a package.</p>

<pre>    Badger::Exporter-&gt;export_symbol('My::Package', 'Foo', \&amp;foosub);
</pre> <h3>export_hook_generator($name,\&amp;code,$nargs)</h3>
<p>This method is used to generate a closure (a fancy way of saying &quot;wrapper subroutine&quot;) around an existing export hook subroutine. Bare naked export hooks are typically written like this:</p>

<pre>    sub code {
        my ($self, $target, $symbol, $more_symbols) = @_
        # your code...
    }
</pre>
<p>Your code is responsible for shifting any arguments it expects off the front of the $more_symbols list. It <i>should</i> also being doing all the messy stuff like making sure the $more_symbols list contains enough arguments and that they're all set to defined values. But I bet you forget sometimes, don't you? That's OK, it's easily done.</p>
<p>The purpose of the export_hook_generator() method is to simplify argument processing so that hooks can be specified as:</p>

<pre>    [\&amp;my_code, $nargs]
</pre>
<p>and written as:</p>

<pre>    sub code {
        my (
            $self, $target, $symbol,    # the usual first three items
            $arg1, $arg2, ..., $argn,   # your $nargs items
            $more_symbols               # the remaining items
        ) = @_
    }
</pre>
<p>The method should be called like something like this:</p>

<pre>    my $hook = Badger::Exporter-&gt;export_hook_generator(
        'wibble', \&amp;code, 2
    );
</pre>
<p>The first argument should be the name of the option that the hook is being generated for. This is used to report any argument errors, e.g.</p>

<pre>    Missing value for the 'wibble' option (2 wanted, 1 available)
</pre>
<p>Or:</p>

<pre>    Missing value for the 'wibble' option (argument 2 of 2 is undefined)
</pre>
<p>The second argument is a reference to your handler subroutine. The third argument is the number of additional arguments your subroutine expects.</p>  <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
