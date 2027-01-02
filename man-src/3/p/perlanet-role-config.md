---
title: "Perlanet::Role::Config(3)"
name: "perlanet-role-config"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-role-config/"
description: "Perlanet::Role::Config – A role to be used in Perlanet traits that read config."
---

<p>Perlanet::Role::Config – A role to be used in Perlanet traits that read config.</p> <h2>SYNOPSIS</h2>
<pre><code>   package Perlanet::Trait::MyConfig;
   use Moose::Role;
   with 'Perlanet::Role::Config';
  # Class method to return the config
  sub get_config_from_somewhere {
    my $class = shift;
    # get_config() is defined in this role
    return $class-&gt;get_config(@_)
  }
  # get_config() calls this to actually read the config.
  sub read_config {
    my $class = shift;
    my %params = @_;
    my $cfg = ...;
    return $cfg;
  }</code></pre><h2>DESCRIPTION</h2>
<p>A role that is used to build Perlanet traits which read config information from various sources.</p>
<p>This role does two things:</p>
<ul> <li>It exposes a method called get_config() which gets the raw config data (using your read_config() method).</li> <li>It forces your trait to define a method called read_config() which actually reads the config and returns it as a hash reference.</li>
</ul> <h3>METHODS</h3>
<p><i>get_config</i></p>
<p>Calls your read_config() method to actually get the config data (as a hash reference) and then munges that data in various ways to get a useful config hash.</p>
<p><i>THIRTY_DAYS</i></p>
<p>Constant to define the default cache expiration time in seconds.</p> <h2>AUTHOR</h2>
<p>Dave Cross, &lt;dave@perlhacks.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2022 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
