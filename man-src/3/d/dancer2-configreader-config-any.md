---
title: "Dancer2::ConfigReader::Config::Any(3)"
name: "dancer2-configreader-config-any"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-configreader-config-any/"
description: "Dancer2::ConfigReader::Config::Any – Config reader for files"
---

<p>Dancer2::ConfigReader::Config::Any – Config reader for files</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This class is an implementation of &quot;Dancer2::Core::Role::ConfigReader&quot;. It reads the configuration files of &quot;Dancer2&quot;.</p>
<p>Please see &quot;Dancer2::Config&quot; for more information.</p>
<p>If you need to add additional functionality to the reading mechanism, you can extend this class. An example of this is providing the possibility to replace random parts of the file config with environmental variables:</p>

<pre>    package Dancer2::ConfigReader::File::Extended;
    use Moo;
    use Dancer2::Core::Types;
    use Carp 'croak';
    extends 'Dancer2::ConfigReader::Config::Any';
    has name =&gt; (
        is      =&gt; 'ro',
        isa     =&gt; Str,
        lazy    =&gt; 0,
        default =&gt; sub {'File::Extended'},
    );
    around read_config =&gt; sub {
        my ($orig, $self) = @_;
        my $config = $orig-&gt;($self, @_);
        $self-&gt;_replace_env_vars($config);
        return $config;
    };
    # Attn. We are traversing along the original data structure all the time,
    # using references, and changing values on the spot, not returning anything.
    sub _replace_env_vars {
        my ( $self, $entry ) = @_;
        if( ref $entry ne 'HASH' &amp;&amp; ref $entry ne 'ARRAY' ) {
            croak 'Param entry is not HASH or ARRAY';
        }
        if( ref $entry eq 'HASH' ) {
            foreach my $value (values %{ $entry }) {
                if( (ref $value) =~ m/(HASH|ARRAY)/msx ) {
                        $self-&gt;_replace_env_vars( $value );
                    } elsif( (ref $value) =~ m/(CODE|REF|GLOB)/msx ) {
                        # Pretty much anything else except SCALAR. Do nothing
                        1;
                    } else {
                        if( $value ) {
                            while( my ($k, $v) = each %ENV) {
                                $value =~ s/ \$ [{] ENV:$k [}] /$v/gmsx;
                            }
                        }
                    }
                }
            } else {
                # ref $entry is 'ARRAY'
                foreach my $value (@{ $entry }) {
                    if( (ref $value) =~ m/(HASH|ARRAY)/msx ) {
                            $self-&gt;_replace_env_vars( $value );
                    } elsif( (ref $value) =~ m/(CODE|REF|GLOB)/msx ) {
                        # Pretty much anything else except SCALAR. Do nothing
                        1;
                    } else {
                        if( $value ) {
                            while( my ($k, $v) = each %ENV) {
                                $value =~ s/ \$ [{] ENV:$k [}] /$v/gmsx;
                            }
                        }
                    }
                }
            }
        return;
    }
    1;
</pre> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the Config Reader class: &quot;Config::Any&quot;.</p> <h3>location</h3>
<p>Absolute path to the directory where the server started.</p> <h3>config_location</h3>
<p>Gets the location from the configuration. Same as &quot;$object-&gt;location&quot;.</p> <h3>environments_location</h3>
<p>Gets the directory where the environment files are stored.</p> <h3>environment</h3>
<p>Returns the name of the environment.</p> <h3>config_files</h3>
<p>List of all the configuration files.</p> <h2>METHODS</h2> <h3>read_config</h3>
<p>Load the configuration files.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
