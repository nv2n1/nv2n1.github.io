---
title: "App::CLI::Command::Help(3)"
name: "app-cli-command-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cli-command-help/"
description: "App::CLI::Command::Help – output PODs of each command"
---

<p>App::CLI::Command::Help – output PODs of each command</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Help;
    use base qw(App::CLI::Command::Help);
    sub run {
        my ($self, @args) = @_;
        # preprocess
        $self-&gt;SUPER(@_);       # App::CLI::Command::Help would output PODs of each command
    }</code></pre><h2>DESCRIPTION</h2>
<p>Your command class should be capitalized.</p>
<p>To add help message , you just add pod in command class:</p>

<pre>    package YourApp::Command::Foo;
    =head1 NAME
    YourApp::Command::Foo - execute foo
    =head1 DESCRIPTION
    blah blah
    =head1 USAGE
    ....
    =cut
</pre>
