---
title: "Template::FAQ(3)"
name: "template-faq"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-faq/"
description: "Template::FAQ – Frequently Asked Questions about the Template Toolkit"
---

<p>Template::FAQ – Frequently Asked Questions about the Template Toolkit</p> <h2>Template Toolkit Language</h2> <h3>Why doesn't [% a = b IF c %] work as expected?</h3>
<p>There's a limitation in the TT2 parser which means that the following code doesn't work as you might expect:</p>

<pre>    [% a = b IF c %]
</pre>
<p>The parser interprets it as an attempt to set &quot;a&quot; to the result of &quot;b IF c&quot;, like this:</p>

<pre>    [% a = (b IF c) %]
</pre>
<p>If you want to set &quot;a = b&quot; only if &quot;c&quot; is true, then do this instead:</p>

<pre>    [% SET a = b IF c %]
</pre>
<p>The explicit &quot;SET&quot; keyword gives the parser the clue it needs to do the right thing.</p> <h3>If I'm using TT to write out a TT template, is there a good way to escape [% and %]?</h3>
<p>You can do something like this:</p>

<pre>    [% stag = &quot;[\%&quot;
       etag = &quot;%\]&quot;
    %]
</pre>
<p>and then:</p>

<pre>    [% stag; 'hello'; etag %]
</pre>
<p>Or you can use the &quot;TAGS&quot; directive, like so:</p>

<pre>    [% TAGS [- -] %]
    [- INCLUDE foo -]   # is a directive
    [% INCLUDE foo %]   # not a directive
</pre> <h3>How do I iterate over a hash?</h3>
<p>This is covered in the Template::Manual::VMethods section of the manual. A list of all the keys that are in the hash can be obtained with the &quot;keys&quot; virtual method. You can then iterate over that list and by looking up each key in turn get the value.</p>

<pre>    [% FOREACH key = product.keys %]
       [% key %] =&gt; [% product.$key %]
    [% END %]
</pre> <h2>Plugins</h2> <h3>How do I get the Table plugin to order data across rather than down?</h3>
<p>Order the data into rows:</p>

<pre>    Steve     Karen     Jeff
    Brooklyn  Nantucket Fairfax
    NY        MA        VA
    [% USE table(data, rows=3) %]
</pre>
<p>Then ask for each column</p>

<pre>    [% FOREACH column = table.cols %]
</pre>
<p>And then print each item in the column going across the output rows</p>

<pre>    [% FOREACH item = column %]
        &lt;td&gt;[% item %]&lt;/td&gt;
    [% END %]
</pre> <h3>Accessing Cookies</h3>
<p>Jeff Boes &lt;jboes@nexcerpt.com&gt; asks:</p>

<pre>    Does anyone have a quick-n-dirty approach to accessing
    cookies from templates?
</pre>
<p>Jonas Liljegren answers:</p>

<pre>    [% USE CGI %]
    &lt;p&gt;The value is [% CGI.cookie('cookie_name') | html %]
</pre>
<p>You will need to have Template::Plugin::CGI installed.</p> <h2>Extending the Template Toolkit</h2> <h3>Can I serve templates from a database?</h3>
<p>Short answer: yes, Chris Nandor has done this for Slash. You need to subclass Template::Provider. See the mailing list archives for further info.</p> <h3>Can I fetch templates via http?</h3>
<p>To do the job properly, you should subclass Template::Provider to &quot;Template::Provider::HTTP&quot; and use a &quot;PREFIX_MAP&quot; option to bind the &quot;http&quot; template prefix to that particular provider (you may want to go digging around in the <i>Changes</i> file around version 2.01 for more info on &quot;PREFIX_MAP&quot; - it may not be properly documented anywhere else...yet!). e.g.</p>

<pre>    use Template::Provider::HTTP;
    my $file = Template::Provider( INCLUDE_PATH =&gt; [...] );
    my $http = Template::Provider::HTTP-&gt;new(...);
    my $tt2  = Template-&gt;new({
        LOAD_TEMPLATES =&gt; [ $file, $http ],
        PREFIX_MAP =&gt; {
            file    =&gt; '0',     # file:foo.html
            http    =&gt; '1',     # http:foo.html
            default =&gt; '0',     # foo.html =&gt; file:foo.html
        }
    });
</pre>
<p>Now a template specified as:</p>

<pre>    [% INCLUDE foo %]
</pre>
<p>will be served by the 'file' provider (the default). Otherwise you can explicitly add a prefix:</p>

<pre>    [% INCLUDE file:foo.html %]
    [% INCLUDE http:foo.html %]
    [% INCLUDE http://www.xyz.com/tt2/header.tt2 %]
</pre>
<p>This same principal can be used to create a DBI template provider. e.g.</p>

<pre>    [% INCLUDE dbi:foo.html %]
</pre>
<p>Alas, we don't yet have a DBI provider as part of the Template Toolkit. There has been some talk on the mailing list about efforts to develop DBI and/or HTTP providers but as yet no-one has stepped forward to take up the challenge...</p>
<p>In the mean time, Craig Barrat's post from the mailing list has some useful pointers on how to achieve this using existing modules. See &lt;http://tt2.org/pipermail/templates/2001-May/000954.html&gt;</p> <h2>Miscellaneous</h2> <h3>How can I find out the name of the main template being processed?</h3>
<p>The &quot;template&quot; variable contains a reference to the Template::Document object for the main template you're processing (i.e. the one provided as the first argument to the Template <b>process()</b> method). The &quot;name&quot; method returns its name.</p>

<pre>    [% template.name %]     # e.g. index.html
</pre> <h3>How can I find out the name of the current template being processed?</h3>
<p>The &quot;template&quot; variable always references the <i>main</i> template being processed. So even if you call [% INCLUDE header %], and that calls [% INCLUDE menu %], the &quot;template&quot; variable will be unchanged.</p>
<p>index.html:</p>

<pre>    [% template.name  %]     # index.html
    [% INCLUDE header %]
</pre>
<p>header:</p>

<pre>    [% template.name  %]     # index.html
    [% INCLUDE menu   %]
</pre>
<p>menu:</p>

<pre>    [% template.name  %]     # index.html
</pre>
<p>In contrast, the &quot;component&quot; variable always references the <i>current</i> template being processed.</p>
<p>index.html</p>

<pre>    [% component.name %]     # index.html
    [% INCLUDE header %]
</pre>
<p>header:</p>

<pre>    [% component.name %]     # header
    [% INCLUDE menu   %]
</pre>
<p>menu:</p>

<pre>    [% component.name  %]     # menu
</pre> <h3>How do I print the modification time of the template or component?</h3>
<p>The &quot;template&quot; and &quot;component&quot; variables reference the main template and the current template being processed (see previous questions). The &quot;modtime&quot; method returns the modification time of the corresponding template file as a number of seconds since the Unix epoch (00:00:00 GMT 1st January 1970).</p>
<p>This number doesn't mean much to anyone (except perhaps serious Unix geeks) so you'll probably want to use the Date plugin to format it for human consumption.</p>

<pre>    [% USE Date %]
    [% template.name %] last modified [% Date.format(template.modtime) %]
</pre> <h3>How can I configure variables on a per-request basis?</h3>
<p>One easy way to achieve this is to define a single &quot;PRE_PROCESS&quot; template which loads in other configuration files based on variables defined or other conditions.</p>
<p>For example, my setup usually looks something like this:</p>

<pre>    PRE_PROCESS =&gt; 'config/main'
</pre>
<p>config/main:</p>

<pre>    [%  DEFAULT  style   = 'text'
                 section =  template.section or 'home';
        PROCESS  config/site
              +  config/urls
              +  config/macros
              + &quot;config/style/$style&quot;
              + &quot;config/section/$section&quot;
              + ...
    %]
</pre>
<p>This allows me to set a single 'style' variable to control which config file gets pre-processed to set my various style options (colours, img paths, etc). For example:</p>
<p>config/style/basic:</p>

<pre>    [%  style = {
            name = style    # save existing 'style' var as 'style.name'
            # define various other style variables....
            col = {
                back =&gt; '#ffffff'
                text =&gt; '#000000'
                    # ...etc...
            }
            logo = {
                    # ...etc...
            }
            # ...etc...
        }
    %]
</pre>
<p>Each source template can declare which section it's in via a META directive:</p>

<pre>  [% META
       title   = 'General Information'
       section = 'info'
  %]
  ...
</pre>
<p>This controls which section configuration file gets loaded to set various other variables for defining the section title, menu, etc.</p>
<p>config/section/info:</p>

<pre>    [%  section = {
            name   = section  # save 'section' var as 'section.name'
            title  = 'Information'
            menu   = [ ... ]
            # ...etc...
        }
    %]
</pre>
<p>This illustrates the basic principal but you can extend it to perform pretty much any kind of per-document initialisation that you require.</p> <h3>Why do I get rubbish for my utf-8 templates?</h3>
<p>First of all, make sure that your template files define a Byte Order Mark &lt;http://en.wikipedia.org/wiki/Byte_Order_Mark&gt;</p>
<p>If you for some reason don't want to add BOM to your templates, you can force Template to use a particular encoding (e.g. &quot;utf8&quot;) for your templates with the &quot;ENCODING&quot; option.</p>

<pre>    my $template = Template-&gt;new({
        ENCODING =&gt; 'utf8'
    });
</pre> <h2>Questions About This FAQ</h2> <h3>Why is this FAQ so short?</h3>
<p>Because we don't have anyone maintaining it.</p> <h3>Can I help?</h3>
<p>Yes please :-)</p>
