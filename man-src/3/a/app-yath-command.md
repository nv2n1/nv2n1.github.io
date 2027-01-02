---
title: "App::Yath::Command(3)"
name: "app-yath-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-command/"
description: "App::Yath::Command – Base class for yath commands"
---

<p>App::Yath::Command – Base class for yath commands</p> <h2>DESCRIPTION</h2>
<p>This is the base class for any/all yath commands. If you wish to add a new yath command you should subclass this package.</p> <h2>SYNOPSIS</h2>
<pre><code>    package App::Yath::Command::mycommand;
    use strict;
    use warnings;
    use App::Yath::Options();
    use parent 'App::Yath::Command';
    # Include existing option sets
    include_options(
        'App::Yath::Options::Debug',
        'App::Yath::Options::PreCommand',
        ...,
    );
    # Add some custom options
    option_group {prefix =&gt; 'mycommand', category =&gt; 'mycommand options'} =&gt; sub {
        option foo =&gt; (
            description =&gt; "the foo option",
            default     =&gt; 0,
        );
    };
    # This is used to sort/group commands in the "yath help" output
    sub group { 'thirdparty' }
    # Brief 1-line summary
    sub summary { "This is a third party command, it does stuff..." }
    # Longer description of the command (used in yath help mycommand)
    sub description {
        return &lt;&lt;"    EOT";
    This command does:
    This
    That
    Those
        EOT
    }
    # Entrypoint
    sub run {
        my $self = shift;
        my $settings = $self-&gt;settings;
        my $args     = $self-&gt;args;
        print "Hello Third Party!\n"
        # Return an exit value.
        return 0;
    }</code></pre><h2>CLASS METHODS</h2>
<dl> 
<dt>$string = $cmd_class-&gt;cli_help(settings =&gt; $settings, options =&gt; $options)</dt> 
<dd>This method generates the command line help for any given command. In general you will NOT want to override this. <p>$settings should be an instance of Test2::Harness::Settings.</p> <p>$options should be an instance of App::Yath::Options if provided. This method is usually capable of filling in the details when this is omitted.</p> </dd> 
<dt>$multi_line_string = $cmd_class-&gt;<b>description()</b></dt> 
<dd>Long-form description of the command. Used in cli_help().</dd> 
<dt>@list = $cmd_class-&gt;<b>doc_args()</b></dt> 
<dd>A list of argument names to the command, used to generate documentation.</dd> 
<dt>$string = $cmd_class-&gt;<b>generate_pod()</b></dt> 
<dd>This can be used to generate POD documentation from the command itself using the other fields listed in this section, as well as all applicable command lines options specified in the command.</dd> 
<dt>$string = $cmd_class-&gt;<b>group()</b></dt> 
<dd>Used for sorting/grouping commands in the &quot;yath help&quot; output. <p>Existing groups:</p>  <pre>    ' test'     # Space in front to make sure test related command float up
    'log'       # Log processing commands
    'persist'   # Commands related to the persistent runner
    'zinit'     # The init command and related command sink to the bottom.
    </pre> <p>Unless your command OBVIOUSLY and CLEARLY belongs in one of the above groups you should probably create your own. Please do not prefix it with a space to make it float, ' test' is a special case, you are not that special.</p> </dd> 
<dt>$string = $cmd_class-&gt;<b>name()</b></dt> 
<dd>Name of the command. By default this is the last part of the package name. You will probably never want to override this.</dd> 
<dt>$short_string = $cmd_class-&gt;<b>summary()</b></dt> 
<dd>A short summary of what this command is.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$bool = $cmd-&gt;<b>always_keep_dir()</b></dt> 
<dd>By default the working directory is deleted when yath exits. Some commands such as App::Yath::Command::start need to keep the directory. Override this method to return true if your command uses the workdir and needs to keep it.</dd> 
<dt>$arrayref = $cmd-&gt;<b>args()</b></dt> 
<dd>Get an arrayref of command line arguments <b>AFTER</b> options have been process/removed.</dd> 
<dt>$bool = $cmd-&gt;<b>internal_only()</b></dt> 
<dd>Set this to true if you do not want your command to show up in the help output.</dd> 
<dt>$exit_code = $cmd-&gt;<b>run()</b></dt> 
<dd>This is the main entrypoint for the command. You <b>MUST</b> override this. This method should return an exit code.</dd> 
<dt>$settings = $cmd-&gt;<b>settings()</b></dt> 
<dd>Get the settings as populated by the command line options.</dd> 
<dt>$cmd-&gt;write_settings_to($directory, $filename)</dt> 
<dd>A helper method to write the settings to a specified directory and filename. File is written as JSON. <p>If you are subclassing another command such as App::Yath::Command::test you may want to override this to a no-op to prevent the settings file from being written, the App::Yath::Command:run command does this.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
