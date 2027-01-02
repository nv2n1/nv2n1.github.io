---
title: "App::CLI(3)"
name: "app-cli"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cli/"
description: "App::CLI – Dispatcher module for command line interface programs"
---

<p>App::CLI – Dispatcher module for command line interface programs</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use base 'App::CLI';        # the DISPATCHER of your App
                                # it's not necessary putting the dispather
                                #  on the top level of your App
    package main;
    MyApp-&gt;dispatch;            # call dispather in where you want
    package MyApp::List;
    use base qw(App::CLI::Command); # any (SUB)COMMAND of your App
    use constant options =&gt; ( 
        "h|help"   =&gt; "help",
        "verbose"  =&gt; "verbose",
        'n|name=s'  =&gt; 'name',
    );
    use constant subcommands =&gt; qw(User Nickname type); # if you want subcommands
                                                        # automatically dispatch to subcommands
                                                        # when invoke $ myapp list [user|nickname|--type]
                                                        # note 'type' lower case in first char
                                                        # is subcommand of old genre which is deprecated
    sub run {
        my ($self, @args) = @_;
        print "verbose" if $self-&gt;{verbose};
        my $name = $self-&gt;{name}; # get arg following long option --name
        if ($self-&gt;{help}) {
            # if $ myapp list --help or $ $ myapp list -h
            # just only output PODs
        } else {
            # do something when imvoking $ my app list 
            # without subcommand and --help
        }
    }
    package MyApp::List::User;
    use base qw(App::CLI::Command);
    use constant options =&gt; (
        "h|help"  =&gt;  "help",
    );
    sub run {
        my ($self,@args) = @_;
        # code for listing user
    }
    pakcage MyApp::List::Nickname;
    use base qw(App::CLI::Command);
    use constant options =&gt; (
        "sort=s"  =&gt;  "sort",
    );
    sub run {
        my ($self,@args) = @_;
        # code for listing nickname
    }
    package MyApp::List::type;   # old genre of subcommand could not be cascading infinitely
    use base qw(MyApp::List);    # should inherit its parents command
    sub run {
        my ($self, @args);
        # run to here when invoking $ myapp list --type 
    }
    package MyApp::Help;
    use base 'App::CLI::Command::Help';
    use constant options =&gt; (
        'verbose' =&gt; 'verbose',
    );
    sub run {
        my ($self, @arg) = @_;
        # do something
        $self-&gt;SUPER(@_); # App::CLI::Command::Help would output PDOs of each command
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;App::CLI&quot; dispatches CLI (command line interface) based commands into command classes. It also supports subcommand and per-command options.</p>
<p><i>get_opt([@config], </i><i>%opt_map</i><i>)</i></p>

<pre>    give options map, process by Getopt::Long::Parser
</pre>
<p><i></i></p>
<p>interface of dispatcher</p>
<p><i>cmd_map($cmd)</i></p>
<p>find package name of subcommand in constant %alias</p>
<p>if it's finded, return ucfirst of the package name,</p>
<p>otherwise, return ucfirst of $cmd itself.</p>
<p><i>get_cmd($cmd, </i><i>@arg</i><i>)</i></p>
<p>return subcommand of first level via $ARGV[0]</p> <h2>SEE ALSO</h2>
<p>App::CLI::Command Getopt::Long</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt; Cornelius Lin &lt;cornelius.howl@gmail.com&gt; shelling &lt;navyblueshellingford@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2006 by Chia-liang Kao &lt;clkao@clkao.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
