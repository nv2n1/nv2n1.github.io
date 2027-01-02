---
title: "SVN::Web::action(3)"
name: "svn-web-action"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-action/"
description: "SVN::Web::action – base class for SVN::Web::actions"
---

<p>SVN::Web::action – base class for SVN::Web::actions</p> <h2>DESCRIPTION</h2>
<p>This is the base class for all SVN::Web actions. It provides a constructor and some useful utility methods that actions may find useful. It also contains documentation for anyone interested in writing new SVN::Web actions.</p> <h2>OVERVIEW</h2>
<p>SVN::Web actions are Perl modules loaded by SVN::Web. They are expected to retrieve some information from the Subversion repository, and return that information ready for the user's browser, optionally via formatting by a Template::Toolkit template.</p>
<p>Action names are listed in the SVN::Web configuration file, <i>config.yaml</i>, in the &quot;actions:&quot; clause. Each entry specifies the class that implements the action, options that are set globally for that action, and metadata that describes when and how the action should appear in the action menu.</p>

<pre>  actions:
    ...
    new_action:
      class: Class::That::Implements::Action
      action_menu:            # Optional
        show:
          - file              # Zero or more of this, ...
          - directory         # ... this ...
          - revision          # ... or this.
          - global            # Or possibly just this one
        link_text: (text)     # Mandatory
        head_only: 1          # Optional
        icon: /a/path         # Optional
      opts:
        option1: value1
        option2: value2
    ...
</pre>
<p>Each action is a class that must implement a run() method.</p> <h2>SUBCLASSING</h2>
<p>Actions should derive from SVN::Web::action. This gives them a default constructor that generates a hash based object.</p>

<pre>  use base 'SVN::Web::action';
</pre> <h2>METHODS</h2> <h3><b>run()</b></h3>
<p>The &quot;run&quot; method is where the action carries out its work.</p>
<p><i>Parameters</i></p>
<p>The method is passed a single parameter, the standard $self hash ref. This contains numerous useful keys.</p>
<dl> 
<dt>$self-&gt;{opts}</dt> 
<dd>The options for this action from <i>config.yaml</i>. Using the example from the OVERVIEW, this would lead to:  <pre>  $self-&gt;{opts} = { 'option1' =&gt; 'value1',
                    'option2' =&gt; 'value2',
                  };
    </pre> </dd> 
<dt>$self-&gt;{cgi}</dt> 
<dd>An instance of a CGI compatible object corresponding to the current request. This is normally an object from either the CGI or CGI::Fast modules, although it is possible to specify another class with the &quot;cgi_class&quot; directive in <i>config.yaml</i>. Since we now use Plack, this is a Plack::Request object. <p>You can use this object to retrieve the values of any parameters passed to your action.</p> <p>For example, if your action takes a &quot;rev&quot; parameter, indicating the repository revision to work on;</p>  <pre>  my $rev = $self-&gt;{cgi}-&gt;param('rev');
    </pre> </dd> 
<dt>$self-&gt;{path}</dt> 
<dd>The path in the repository that was passed to the action.</dd> 
<dt>$self-&gt;{navpaths}</dt> 
<dd>A reference to an array of path components, one for each directory (and possible final file) in $self-&gt;{path}. Equivalent to &quot;[ split('/', $self-&gt;{path}) ]&quot;</dd> 
<dt>$self-&gt;{config}</dt> 
<dd>The config hash, as read by YAML from <i>config.yaml</i>. Directives from the config file are second level hash keys. For example, the &quot;actions&quot; configuration directive contains a list of valid actions.  <pre>  my @valid_actions = @{ $self-&gt;{config}-&gt;{actions} };
    </pre> </dd> 
<dt>$self-&gt;{reposname}</dt> 
<dd>The symbolic name of the repository being accessed.</dd> 
<dt>$self-&gt;{repos}</dt> 
<dd>A instance of the SVN::Repos class, corresponding to the repository being accessed. This repository has already been opened. <p>For example, to find the youngest (i.e., most recent) revision of the repository;</p>  <pre>  my $yr = $self-&gt;{repos}-&gt;fs()-&gt;youngest_rev();
    </pre> </dd> 
<dt>$self-&gt;{action}</dt> 
<dd>The action that has been requested. It's possible for multiple action names to be mapped to a single class in the config file, and this lets you differentiate between them.</dd> 
<dt>$self-&gt;{script}</dt> 
<dd>The URL for the currently running script.</dd>
</dl>
<p><i>Return value</i></p>
<p>The return value from run() determines how the data from the action is displayed.</p>
<p>Using a template</p>
<p>If run() wants a template to be displayed containing formatted data from the method then the hash ref should contain two keys.</p>
<dl> 
<dt>template</dt> 
<dd>This is the name of the template to return. By convention the template and the action share the same name.</dd> 
<dt>data</dt> 
<dd>This is a hash ref. The hash keys become variables of the same name in the template.</dd>
</dl>
<p>The character set and MIME type can also be specified, in the &quot;charset&quot; and &quot;mimetype&quot; keys. If these values are not specified then they default to &quot;UTF-8&quot; and &quot;text/html&quot; respectively.</p>
<p>E.g., for an action named &quot;my_action&quot;, using a template called &quot;my_action&quot; that looks like this:</p>

<pre>  &lt;p&gt;The youngest interesting revision of [% file %] is [% rev %].&lt;/p&gt;
</pre>
<p>then this code would be appropriate.</p>

<pre>  # $rev and $file set earlier in the method
  return { template =&gt; 'my_action',
           data     =&gt; { rev  =&gt; $rev,
                         file =&gt; $file,
                       },
         };
</pre>
<p>Returning data with optional charset and MIME type</p>
<p>If the action does not want to use a template and just wants to return data, but retain control of the character set and MIME type, run() should return a hash ref. This should contain a key called &quot;body&quot;, the value of which will be sent directly to the browser.</p>
<p>The character set and MIME type can also be specified, in the &quot;charset&quot; and &quot;mimetype&quot; keys. If these values are not specified then they default to &quot;UTF-8&quot; and &quot;text/html&quot; respectively.</p>
<p>E.g., for an action that generates a PNG image from data in the repository (perhaps using SVN::Churn);</p>

<pre>  # $png contains the PNG image, created earlier in the method
  return { mimetype =&gt; 'image/png',
           body     =&gt; $png
         };
</pre>
<p>Returning HTML with default charset and MIME type</p>
<p>If the action just wants to return HTML in UTF-8, it can return a single scalar that contains the HTML to be sent to the browser.</p>

<pre>  return &quot;&lt;p&gt;hello, world&lt;/p&gt;&quot;;
</pre> <h2>UTILITY METHODS</h2>
<p>The following methods are intended to share common code among actions.</p> <h3>recent_interesting_rev($path, $rev)</h3>
<p>Given a repository path, and a revision number, returns the most recent interesting revision for the path that is the same as, or older (i.e., smaller) than the revision number.</p>
<p>If called in an array context it returns all the arguments normally passed to a log message receiver.</p> <h3><b>get_revs()</b></h3>
<p>Returns a list of 4 items. In order, they are:</p>
<dl> 
<dt>Explicit rev</dt> 
<dd>The value of any CGI &quot;rev&quot; parameter passed to the action ($exp_rev).</dd> 
<dt>Youngest rev</dt> 
<dd>The repository's youngest revision ($yng_rev) for the current path. This is not necessarily the same as the repositories youngest revision.</dd> 
<dt>Actual rev</dt> 
<dd>The actual revision ($act_rev) that will be acted on. This is the explicit rev, if it's defined, otherwise it's the youngest rev.</dd> 
<dt>Head</dt> 
<dd>A boolean value indicating whether or not we can be considered to be at the HEAD of the repository ($at_head).</dd>
</dl> <h3><b>format_svn_timestamp()</b></h3>
<p>Given a cstring that represents a Subversion time, format the time using <b>POSIX::strftime()</b> and the current settings of the &quot;timedate_format&quot; and &quot;timezone&quot; configuration directives.</p> <h2>CACHING</h2>
<p>If the output from the action can usefully be cached then consider implementing a &quot;cache_key&quot; method.</p>
<p>This method receives the same parameters as the run() method, and must use those parameters to generate a unique key for the content generated by the run() method.</p>
<p>For example, consider the standard &quot;Revision&quot; action. This action only depends on a single parameter -- the repository revision number. So that makes a good cache key.</p>

<pre>  sub cache_key {
      my $self = shift;
      return $self-&gt;{cgi}-&gt;param('rev');
  }
</pre>
<p>Other actions may have more complicated keys.</p> <h2>ERRORS AND EXCEPTIONS</h2>
<p>If your action needs to fail for some reason -- perhaps the parameters passed to it are incorrect, or the user lacks the necessary permissions, then throw an exception.</p>
<p>Exceptions, along with examples, are described in SVN::Web::X.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>Copyright 2012 by Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
