---
title: "perlanet(1)"
name: "perlanet"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlanet/"
description: "perlanet – command line interface to Perlanet.pm"
---

<p>perlanet – command line interface to Perlanet.pm</p> <h2>SYNOPSIS</h2>
<pre><code>  $ perlanet</code></pre><p>Or</p><pre><code>  $ perlanet config_file</code></pre><h2>DESCRIPTION</h2>
<p>&quot;perlanet&quot; is a command line program for aggregating web feeds (both Atom and RSS) and publishing a new web page and a new web feed containing the results of that aggregation.</p> <h2>COMMAND LINE ARGUMENTS</h2>
<p>&quot;perlanet&quot; takes one optional command line argument, which is the name of a configuration file to use. If no filename is given then the program looks for a file called &quot;perlanetrc&quot; in the current directory.</p> <h2>CONFIGURATION FILE</h2>
<p>&quot;perlanet&quot; requires a configuration file which contains details of which feeds to aggregate and what to do with the results of the aggregation. By default, &quot;perlanet&quot; looks for a file called &quot;perlanetrc&quot; in the current directory, but this name can be overridden by passing the name of a different file when calling the program.</p>
<p>The configuration file is in YAML format. YAML is a simple text-based file format. See &lt;http://yaml.org/&gt; for further details.</p> <h3>Configuration Options</h3>
<p>The configuration file can contain the following options.</p>
<dl> 
<dt>title</dt> 
<dd>The title of the resulting page and web feed. This option is mandatory.</dd> 
<dt>description</dt> 
<dd>The description of the resulting page and web feed. This option is mandatory.</dd> 
<dt>url</dt> 
<dd>A URL which will be associated with the resulting page and web feed. This will usually be the address where the web page will be published. This option is mandatory.</dd> 
<dt>author</dt> 
<dd>The name and email address of the author of the aggregated content. This item has two sub-items - one each for the name and email address. This option is mandatory.</dd> 
<dt>agent</dt> 
<dd>This optional entry defines the agent string that perlanet will use when requesting data from web sites. It's the name of the program that site owners will see in their web site access logs. Although it is optional, it is strongly recommended that you give a value for this configuration option and that the value you use includes contact details so that web site owners can get in touch with you if they have any concerns about your use of their site.</dd> 
<dt>entries</dt> 
<dd>The maximum number of entries to include in the aggregated content. This option is mandatory.</dd> 
<dt>entries_per_feed</dt> 
<dd>The &quot;entries&quot; value above defines the total number of entries in the aggregated output feed. The &lt;entries_per_feed&gt; value defines the number of entries to take from each of your source feeds. For example, if this is set to 1 then there will only be one entry from each feed in your output. If this value is 0 (or missing) then all values from all source feeds are used.</dd> 
<dt>entry_sort_order</dt> 
<dd>Entries have two dates, issued (which is the date that the item was first published) and modified (which is the date that the item was last updated). This configuration option controls which of these two dates are used to sort the entries in a feed. It can be one of the two values &quot;issued&quot; or &quot;modified&quot;. If this option is omitted, then &quot;modified&quot; is used.</dd> 
<dt>cutoff_duration</dt> 
<dd>Sometimes you might want your generated feed to only contain entries from, say, the last month. You can do that with the &quot;cutoff_duration&quot; configuration option. This takes the form of sub-parameters which are in the same format as you would use when calling the constructor for DateTime::Duration (which isn't surprising as that's what happens to them). For example the to exclude entries that are more than a month old, you would use:  <pre>    cutoff_duration:
      months: 1
    </pre> </dd> 
<dt>opml</dt> 
<dd>The system can optionally create an OPML file containing details of the feeds which are being aggregated. This optional option controls whether or not this file is created. If it exists, it should be the name of the OPML file to be created. If an OPML file is being created, then the &quot;feeds&quot; options (described below) will all require a &quot;web&quot; sub-option.</dd> 
<dt>page</dt> 
<dd>This mandatory option contains the details of the web page to be created. There are two sub-options - &quot;file&quot; gives the name of the file to be created and &quot;template&quot; gives the name of a Template Toolkit template which will be processed in order to create this file. See the section &quot;Output Template&quot; for more details on this template, and the web site &lt;http://tt2.org/&gt; for more information about the Template Toolkit.</dd> 
<dt>feed</dt> 
<dd>This mandatory option contains the details of the web feed to be created. There are two sub-options - &quot;file&quot; gives the name of the file to be created and &quot;format&quot; gives the format of the output (currently 'Atom' or 'RSS').</dd> 
<dt>cache_dir</dt> 
<dd>This if you give a directory name in this option then perlanet will use the cache facility of URI::Fetch. This means that web feeds will only be downloaded when they change.</dd> 
<dt>feeds</dt> 
<dd>This mandatory option gives details of the web feeds to be aggregated. Each item on the list has one mandatory sub-option and two optional sub-options. The mandatory sub-option is &quot;url&quot; which gives the URL of the feed. The optional sub-option &quot;title&quot; gives a title to the feed which can be used to identify the entries that originate from this feed. The optional &quot;web&quot; sub-option gives a web site URL associated with the feed (often the address of the web site that the feed comes from). This can be used to create a list of the aggregated sites. The &quot;web&quot; sub-option becomes mandatory if you are creating an OPML file. You can also add a &quot;max_entries&quot; option which will override the global &quot;entries_per_feed&quot; setting. If this setting exists and is set to zero, then the output feed will contain all of the entries from this input feed.</dd>
</dl> <h3>Example Configuration File</h3>
<pre>  title: planet test
  description: A Test Planet
  url: http://planet.example.com/
  author:
    name: Dave Cross
    email: dave@dave.org.uk
  entries: 20
  opml: opml.xml
  page:
    file: index.html
    template: index.tt
  feed:
    file: atom.xml
    format: Atom
  cache_dir: /tmp/feeds
  feeds:
    - url: http://blog.dave.org.uk/atom.xml
      title: Dave's Blog
      web: http://blog.dave.org.uk/
    - url: http://use.perl.org/~davorg/journal/rss
      title: Dave's use.perl Journal
      web: http://use.perl.org/~davorg/journal/
    - url: http://www.oreillynet.com/pub/feed/31?au=2607
      title: Dave on O'Reillynet
      web: http://www.oreillynet.com/pub/au/2607
</pre> <h3>Output Template</h3>
<p>The web page is created from a Template Toolkit template. This template is passed two variables.</p>
<dl> 
<dt>feed</dt> 
<dd>This is the XML::Feed object which has been used to create the aggregated feed. See the XML::Feed documentation for details of the data that is held in this object.</dd> 
<dt>cfg</dt> 
<dd>This is the contents of the configuration file, converted to a (nested) Perl hash.</dd>
</dl> <h3>Example Output Template</h3>
<p>This is a simple template which uses the &quot;feed&quot; variable to display details of the aggregated feeds.</p>

<pre>  &lt;!DOCTYPE html PUBLIC &quot;-//W3C//DTD XHTML 1.0 Transitional//EN&quot;
      &quot;http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd&quot;&gt;
  &lt;html xmlns=&quot;http://www.w3.org/1999/xhtml&quot;&gt;
  &lt;html&gt;
    &lt;head&gt;
      &lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html; charset=utf-8&quot; /&gt;
      &lt;title&gt;[% feed.title %]&lt;/title&gt;
    &lt;/head&gt;
    &lt;body&gt;
      &lt;h1&gt;[% feed.title | html %]&lt;/h1&gt;
      &lt;p&gt;[% feed.description | html %]&lt;/p&gt;
  [% FOREACH entry IN feed.entries %]
      &lt;h2&gt;&lt;a href=&quot;[% entry.link | url | html %]&quot;&gt;[% entry.title | html %]&lt;/h2&gt;&lt;/a&gt;
      [% entry.content.body %]
  [% IF entry.author OR entry.issued %]
      &lt;p&gt;Published[% IF entry.author %] by [% entry.author | html; END %]
      [% IF entry.issued %] on [% entry.issued | html; END %]&lt;/p&gt;
  [% END %]
  [% END %]
      &lt;hr /&gt;
      &lt;address&gt;[% feed.author | html %] / [% feed.modified | html %]&lt;/address&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>In the future, the Perlanet wiki at &lt;http://wiki.github.com/davorg/perlanet&gt; will contain a cookbook of useful ideas to include in the output template.</p> <h2>SUPPORT</h2>
<p>To report bugs in Perlanet, please use the CPAN request tracker. You can either use the web page at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Perlanet&gt; or send an email to bug-Perlanet@rt.cpan.org.</p> <h2>SEE ALSO</h2>
<ul> <li>perlanet</li> <li>Plagger</li>
</ul> <h2>AUTHOR</h2>
<p>Dave Cross, &lt;dave@perlhacks.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008 by Magnum Solutions Ltd.</p>
<p>This program library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
