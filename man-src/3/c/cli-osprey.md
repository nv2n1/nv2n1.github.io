---
title: "CLI::Osprey(3)"
name: "cli-osprey"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-osprey/"
description: "CLI::Osprey – MooX::Options + MooX::Cmd + Sanity"
---

<p>CLI::Osprey – MooX::Options + MooX::Cmd + Sanity</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<p>in Hello.pm</p><pre><code>    package Hello;
    use Moo;
    use CLI::Osprey;
    option 'message' =&gt; (
        is =&gt; 'ro',
        format =&gt; 's',
        doc =&gt; 'The message to display',
        default =&gt; 'Hello world!',
    );
    sub run {
        my ($self) = @_;
        print $self-&gt;message, "\n";
    }</code></pre><p>In hello.pl</p><pre><code>    use Hello;
    Hello-&gt;new_with_options-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>CLI::Osprey is a module to assist in writing commandline applications with M* OO modules (Moose, Moo, Mo). With it, you structure your app as one or more modules, which get instantiated with the commandline arguments as attributes. Arguments are parsed using Getopt::Long::Descriptive, and both long and short help messages as well as complete manual pages are automatically generated. An app can be a single command with options, or have sub-commands (like &quot;git&quot;). Sub-commands can be defined as modules (with options of their own) or as simple coderefs.</p> <h3>Differences from MooX::Options</h3>
<p>Osprey is deliberately similar to MooX::Options, and porting an app that uses MooX::Options to Osprey should be fairly simple in most cases. However there are a few important differences:</p>
<ul> <li>Osprey is pure-perl, without any mandatory XS dependencies, meaning it can be used in fatpacked scripts, and other situations where you may need to run on diverse machines, where a C compiler and control over the ennvironment aren't guaranteed.</li> <li>Osprey's support for sub-commands is built-in from the beginning. We think this makes for a better experience than MooX::Options + MooX::Cmd.</li> <li>While MooX::Options requires an option's primary name to be the same as the attribute that holds it, and MooX::Cmd derives a sub-command's name from the name of the module that implements it, Osprey separates these, so that Perl identifier naming conventions don't dictate your command line interface.</li> <li>Osprey doesn't use an automatic module finder (like Module::Pluggable) to locate modules for sub-commands; their names are given explicitly. This small amount of additional typing gives you more control and less fragility.</li>
</ul>
<p>There are also a few things MooX::Options has that Osprey lacks. While they may be added in the future, I haven't seen the need yet. Currently known missing feeatures are JSON options, &quot;config_from_file&quot; support, &quot;autosplit&quot;, and &quot;autorange&quot;.</p>
<p>For JSON support, you can use a coercion on the attribute, turning it from a string to a ref via &quot;decode_json&quot;.</p>
<p>To default an app's options from a config file, you may want to do something like this in your script file:</p>

<pre>    use JSON 'decode_json';
    use Path::Tiny;
    MyApp-&gt;new_with_options(
        map decode_json(path($_)-&gt;slurp),
        grep -f,
        &quot;$ENV{HOME}/.myapprc&quot;
    )-&gt;run;
</pre>
<p>Provided that &quot;prefer_commandline&quot; is true (which is the default), any options in &quot;.myapprc&quot; will be used as defaults if that file exists, but will still be overrideable from the commandline.</p> <h2>IMPORTED METHODS</h2>
<p>The following methods, will be imported into a class that uses CLI::Osprey:</p> <h3>new_with_options</h3>
<p>Parses commandline arguments, validates them, and calls the &quot;new&quot; method with the resulting parameters. Any parameters passed to &quot;new_with_options&quot; will also be passed to &quot;new&quot;; the &quot;prefer_commandline&quot; import option controls which overrides which.</p> <h3>option</h3>
<p>The &quot;option&quot; keyword acts like &quot;has&quot; (and accepts all of the arguments that &quot;has&quot; does), but also registers the attribute as a commandline option. See &quot;OPTION PARAMETERS&quot; for usage.</p> <h3>osprey_usage($code, @messages)</h3>
<p>Displays a short usage message, the same as if the app was invoked with the &quot;-h&quot; option. Also displays the lines of text in @messages if any are passed. If $code is passed a defined value, exits with that as a status.</p> <h3>osprey_help($code)</h3>
<p>Displays a more substantial usage message, the same as if the app was invoked with the &quot;--help&quot; option. If $code is passed a defined value, exits with that as a status.</p> <h3>osprey_man</h3>
<p>Displays a manual page for the app, containing long descriptive text (if provided) about each command and option, then exits.</p> <h2>IMPORT PARAMETERS</h2>
<p>The parameters to &quot;use CLI::Osprey&quot; serve two roles: to customize Osprey's behavior, and to provide information about the app and its options for use in the usage messages. They are:</p> <h3>abbreviate</h3>
<p>Default: true.</p>
<p>If &quot;abbreviate&quot; is set to a true value, then long options can be abbreviated to the point of uniqueness. That is, &quot;--long-option-name&quot; can be called as &quot;--lon&quot; as long as there are no other options starting with those letters. An option can always be called by its full name, even if it is a prefix of some longer option's name. If &quot;abbreviate&quot; is false, options must always be called by their full names (or by a defined short name).</p> <h3>added_order</h3>
<p>Default: true.</p>
<p>If &quot;added_order&quot; is set to a true value, then two options with the same &quot;order&quot; (or none at all) will appear in the help text in the same order as their &quot;option&quot; keywords were executed. If it is false, they will appear in alphabetical order instead.</p> <h3>desc</h3>
<p>Default: none.</p>
<p>A short description of the command, to be shown at the top of the manual page, and in the listing of subcommands if this command is a subcommand.</p> <h3>description_pod</h3>
<p>Default: none.</p>
<p>A description, of any length, in POD format, to be included as the &quot;DESCRIPTION&quot; section of the command's manual page.</p> <h3>extra_pod</h3>
<p>Default: none.</p>
<p>Arbitrary extra POD to be included between the &quot;DESCRIPTION&quot; and &quot;OPTIONS&quot; sections of the manual page.</p> <h3>getopt_options</h3>
<p>Default: &quot;['require_order']&quot;.</p>
<p>Contains a list of options to control option parsing behavior (see &quot;Configuring Getopt::Long&quot; in Getopt::Long). Note, however, that many of these are not helpful with Osprey, and that using &quot;permute&quot; will likely break subcommands entirely. MooX::Options calls this parameter &quot;flavour&quot;.</p> <h3>prefer_commandline</h3>
<p>Default: true.</p>
<p>If true, command-line options override key/value pairs passed to &quot;new_with_options&quot;. If false, the reverse is true.</p> <h3>preserve_argv</h3>
<p>Default: false.</p>
<p>If true, the @ARGV array will be localized for the duration of &quot;new_with_options&quot;, and will be left in the same state after option parsing as it was before. If false, the @ARGV array will be modified by option parsing, removing any recognized options, values, and subcommands, and leaving behind any positional parameters or anything after and including a &quot;--&quot; separator.</p> <h3>usage_string</h3>
<p>Default: &quot;USAGE: $program_name %o&quot;</p>
<p>Provides the header of the usage message printed in response to the &quot;-h&quot; option or an error in option processing. The format of the string is described in &quot;$usage_desc&quot; in Getopt::Long::Descriptive.</p> <h3>on_demand</h3>
<p>Default: false</p>
<p>If set to a true value, the commands' modules won't be loaded at compile time, but if the command is invoked. This is useful for minimizing compile time if the application has a lot of commands or the commands are on the heavy side. Note that enabling the feature may interfere with the ability to fatpack the application.</p> <h2>OPTION PARAMETERS</h2> <h3>doc</h3>
<p>Default: None.</p>
<p>Documentation for the option, used in &quot;--help&quot; output. For best results, should be no more than a short paragraph.</p> <h3>format</h3>
<p>Default: None (i.e. boolean).</p>
<p>The format of the option argument, same as Getopt::Long. An option with no format is a boolean, not taking an additional argument. Other formats are:</p>
<dl> 
<dt>s</dt> 
<dd>string</dd> 
<dt>i</dt> 
<dd>decimal integer</dd> 
<dt>o</dt> 
<dd>integer (supports &quot;0x&quot; for hex, &quot;0b&quot; for binary, and 0 for octal).</dd> 
<dt>f</dt> 
<dd>floating-point number</dd>
</dl> <h3>format_doc</h3>
<p>Default: depends on &quot;format&quot;.</p>
<p>Describes the type of an option's argument. For example, if the string option &quot;copy-to&quot; specifies a hostname, you can give it &quot;format_doc =&gt; &quot;hostname&quot;&quot; and it will display as &quot;<b>--copy-to</b> <i>hostname</i>&quot; in the help text, instead of &quot;<b>--copy-to</b> <i>string</i>&quot;.</p> <h3>hidden</h3>
<p>Default: <b>false</b>.</p>
<p>A &quot;hidden&quot; option will be recognized, but not listed in automatically generated documentation.</p> <h3>negatable</h3>
<p>Default: <b>false</b>.</p>
<p>Adds the &quot;--no-&quot; version of the option, which sets it to a false value. Equivalent to &quot;!&quot; in Getopt::Long.</p> <h3>option</h3>
<p>Default: Same as the attribute name, with underscores replaced by hyphens.</p>
<p>Allows the command-line option for an attribute to differ from the attribute name -- like &quot;init_arg&quot; except for the commandline.</p> <h3>long_doc</h3>
<p>Default: none.</p>
<p>Long documentation of the option for the manual page. This is POD, so POD formatting is available, and paragraphs need to be separated by &quot;\n\n&quot;. If not provided, the short documentation will be used instead.</p> <h3>order</h3>
<p>Default: None.</p>
<p>Allows controlling the order that options are listed in the help text. Options without an order attribute are sorted by the order their &quot;option&quot; statements are executed, if &quot;added_order&quot; is true, and by alphabetical order otherwise. Options without an explicit order are placed as though they had order 9999, so use small values to sort before automatically-sorted options, and values of 10000 or greater to sort at the end.</p> <h3>repeatable</h3>
<p>Default: <b>false</b>.</p>
<p>Allows an option to be specified more than once. When used on a &quot;boolean&quot; option with no &quot;format&quot;, each appearace of the option will increment the value by 1 (equivalent to &quot;+&quot; in Getopt::Long). When used on an option with arguments, produces an arrayref, one value per appearance of the option.</p> <h3>required</h3>
<p>Default: <b>false</b>.</p>
<p>This is a Moo/Moose feature honored by Osprey. A &quot;required&quot; attribute must be passed on the commandline unless it's passed to the constructor. Generated documentation will show the option as non-optional.</p> <h3>short</h3>
<p>Default: None.</p>
<p>Gives an option a single-character &quot;short&quot; form, e.g. &quot;-v&quot; for &quot;--verbose&quot;.</p> <h3>spacer_before</h3>
<p>Default: <b>false</b>.</p>
<p>Causes a blank line to appear before this option in help output.</p> <h3>spacer_after</h3>
<p>Default: <b>false</b>.</p>
<p>Causes a blank line to appear after this option in help output.</p> <h2>SUBCOMMANDS</h2>
<p>An Osprey command can have subcommands with their own options, documentation, etc., allowing for complicated applications under the roof of a single command. Osprey will parse the options for all of the commands in the chain, and construct them in top-to-bottom order, with each subcommand receiving a reference to its parent.</p> <h3>Subcommand Classes</h3>
<p>A subcommand can be another class, which also uses &quot;CLI::Osprey&quot;. For example:</p>

<pre>    package MyApp;
    use Moo;
    use CLI::Osprey;
    option verbose =&gt; (
        is =&gt; 'ro',
        short =&gt; 'v',
    );
    subcommand frobnicate =&gt; 'MyApp::Frobnicate';
    package MyApp::Frobnicate;
    use Moo;
    use CLI::Osprey;
    option target =&gt; (
        is =&gt; 'ro',
        format =&gt; 's',
    );
    sub run {
        my ($self) = @_;
        if ($self-&gt;parent_command-&gt;verbose) {
            say &quot;Be dangerous, and unpredictable... and make a lot of noise.&quot;;
        }
        $self-&gt;do_something_with($self-&gt;target);
    }
</pre> <h3>Inline Subcommands</h3>
<p>A subcommand can also be specified as a coderef, for when a separate class would be excessive. For example:</p>

<pre>    package Greet;
    use Moo;
    use CLI::Osprey;
    option target =&gt; (
        is =&gt; 'ro',
        default =&gt; &quot;world&quot;,
    );
    subcommand hello =&gt; sub {
        my ($self, $parent) = @_;
        say &quot;Hello &quot;, $parent-&gt;target;
    };
    subcommand goodbye =&gt; sub {
        my ($self, $parent) = @_;
        say &quot;Goodbye &quot;, $parent-&gt;target;
    };
</pre>
<p>which can be invoked as &quot;greet --target world hello&quot;. Inline subcommands are implemented using CLI::Osprey::InlineSubcommand.</p> <h2>THANKS</h2>
<p>This module is based heavily on code from MooX::Options and takes strong inspiration from MooX::Cmd and MooX::Options::Actions. Thanks to celogeek, Jens Reshack, Getty, Tom Bloor, and all contributors to those modules. Thanks to mst for prodding me to do this. Thanks Grinnz for helping me update my dzillage.</p> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;arodland@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
