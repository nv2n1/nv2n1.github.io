---
title: "REST::Application::Routes(3)"
name: "rest-application-routes"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rest-application-routes/"
description: "REST::Application::Routes – An implementation of Ruby on Rails type routes."
---

<p>REST::Application::Routes – An implementation of Ruby on Rails type routes.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use base 'REST::Application::Routes';
    my $obj = REST::Application::Routes-&gt;new();
    $obj-&gt;loadResource(
        '/data/workspaces/:ws/pages/:page', =&gt; \&amp;do_thing,
        # ... other routes here ...
    );
    sub do_thing {
        my %vars = @_;
        print $vars{ws} . " " . $vars{page} . "\n";
    }
    # Now, in some other place.  Maybe a CGI file or an Apache handler, do:
    use MyApp;
    MyApp-&gt;new-&gt;run("/data/workspaces/cows/pages/good"); # prints "cows good"</code></pre><h2>DESCRIPTION</h2>
<p>Ruby on Rails has this concept of routes. Routes are URI path info templates which are tied to specific code (i.e. Controllers and Actions in Rails). That is routes consist of key value pairs, called the route map, where the key is the path info template and the value is a code reference.</p>
<p>A template is of the form: &quot;/foo/:variable/bar&quot; where variables are always prefaced with a colon. When a given path is passed to &quot;run()&quot; the code reference which the template maps to will be passed a hash where the keys are the variable names (sans colon) and the values are what was specified in place of the variables.</p>
<p>The route map is ordered, so the most specific matching template is used and so you should order your templates from least generic to most generic.</p>
<p>See REST::Application for details. The only difference between this module and that one is that this one uses URI templates as keys in the &quot;resourceHooks&quot; rather than regexes.</p> <h2>METHODS</h2>
<p>These are methods which REST::Application::Routes has but its superclass does not.</p> <h3><b>getTemplateVars()</b></h3>
<p>Returns a hash whose keys are the &quot;:symbols&quot; from the URI template and whose values are what where matched to be there. It is assumed that this method is called either from within or after &quot;loadResource()&quot; is called. Otherwise you're likely to get an empty hash back.</p> <h3><b>getLastMatchTemplate()</b></h3>
<p>This is an alias for &quot;getLastMatchPattern()&quot;, since this class is about templates rather than regexes.</p> <h2>AUTHORS</h2>
<p>Matthew O'Connor &lt;matthew@canonical.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software. It is subject to the same license as Perl itself.</p> <h2>SEE ALSO</h2>
<p>REST::Application, &lt;http://manuals.rubyonrails.com/read/chapter/65&gt;</p>
