---
title: "MooseX::Attribute::ENV(3)"
name: "moosex-attribute-env"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attribute-env/"
description: "MooseX::Attribute::ENV – Set default of an attribute to a value from %ENV"
---

<p>MooseX::Attribute::ENV – Set default of an attribute to a value from %ENV</p> <h2>SYNOPSIS</h2>
<p>The following is example usage for this attribute trait.</p><pre><code>        package MyApp::MyClass;
        use Moose;
        use MooseX::Attribute::ENV;
        ## Checks $ENV{username} and $ENV{USERNAME}
        has 'username' =&gt; (
                traits =&gt; ['ENV'],
        );
        ## Checks $ENV{GLOBAL_PASSWORD}
        has 'password' =&gt; (
                traits =&gt; ['ENV'],
                env_key =&gt; 'GLOBAL_PASSWORD',
        );
        ## Checks $ENV{last_login}, $ENV{LAST_LOGIN} and then uses the default
        has 'last_login' =&gt; (
                traits =&gt; ['ENV'],
                default =&gt; sub {localtime},
        );
        ## Checks $ENV{XXX_config_name} and $ENV{XXX_CONFIG_NAME}
        has 'config_name' =&gt; (
                traits =&gt; ['ENV'],
                env_prefix =&gt; 'XXX',
        );
        ## Checks $ENV{MyApp_MyClass_extra} and $ENV{MYAPP_MYCLASS_EXTRA}
        has 'extra' =&gt; (
                traits =&gt; ['ENV'],
                env_package_prefix =&gt; 1,
        );</code></pre><p>Please see the test cases for more detailed examples.</p><h2>DESCRIPTION</h2>
<p>This is a Moose attribute trait that you use when you want the default value for an attribute to be populated from the %ENV hash. So, for example if you have set the environment variable USERNAME = 'John' you can do:</p>

<pre>        package MyApp::MyClass;
        use Moose;
        use MooseX::Attribute::ENV;
        has 'username' =&gt; (is=&gt;'ro', traits=&gt;['ENV']);
        package main;
        my $myclass = MyApp::MyClass-&gt;new();
        print $myclass-&gt;username; # STDOUT =&gt; 'John';
</pre>
<p>This is basically similar functionality to something like:</p>

<pre>        has 'attr' =&gt; (
                is=&gt;'ro',
                default=&gt; sub {
                        $ENV{uc 'attr'};
                },
        );
</pre>
<p>but this module has a few other features that offer merit, as well as being a simple enough attribute trait that I hope it can serve as a learning tool.</p>
<p>If the named key isn't found in %ENV, then defaults will execute as normal.</p> <h2>ATTRIBUTES</h2>
<p>This role defines the following attributes.</p> <h3>env_key ($Str)</h3>
<p>By default we look for a key in %ENV based on the actual attribute name. If want or need to override this behavior, you can use this modifier.</p> <h3>env_prefix ($Str)</h3>
<p>A prefix to attach to the generated filename. The prefix is prepended with a trailing underscore. For example, if you attribute was 'attr' and your set a prefix of 'xxx' then we'd check for $ENV{xxx_attr} and $ENV{XXX_ATTR}.</p> <h3>env_package_prefix ($Bool)</h3>
<p>Similar to env_prefix, but automatically sets the prefix based on the consuming classes package name. So if your attribute is 'attr' and it's in a package called: 'Myapp::Myclass' the follow keys in %ENV will be examined:</p>
<p>* Myapp_Myclass_attr * MYAPP_MYCLASS_ATTR</p>
<p>Please be aware that if you use this feature, your attribute will automatically be converted to lazy, which might effect any default subrefs you also assign to this attribute.</p>
<p>Please note that you can't currently use this option along with the option 'lazy_build'. That might change in a future release, however since these attributes are likely to hold simple strings the lazy_build option probably won't be missed.</p> <h2>METHODS</h2>
<p>This module defines the following methods.</p> <h3>_process_options</h3>
<p>Overload method so that we can assign the default to be what's in %ENV</p> <h2>AUTHOR</h2>
<p>John Napiorkowski, &quot;&lt;jjnapiork at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to:</p>

<pre>        C&lt;MooseX-Attribute-ENV at rt.cpan.org&gt;
</pre>
<p>or through the web interface at:</p>

<pre>        L&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooseX-Attribute-ENV&gt;
</pre>
<p>I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooseX::Attribute::ENV
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooseX-Attribute-ENV&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooseX-Attribute-ENV&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooseX-Attribute-ENV&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/DBIx-Class-PopulateMore&gt;</p> </li>
</ul> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
