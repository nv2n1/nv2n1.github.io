---
title: "Petal::Cookbook(3)"
name: "petal-cookbook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal-cookbook/"
description: "Petal::Cookbook – Recipes for building templates with Petal"
---

<p>Petal::Cookbook – Recipes for building templates with Petal</p> <h2>DESCRIPTION</h2>
<p>This document contains some examples of Petal template usage. Most of these examples deal with using Petal to generate HTML files from HTML templates.</p> <h2>BASICS</h2> <h3>Template location</h3>
<p>When using Petal for web application development, your templates should not need to be accessible by the webserver. In fact, it could be a security risk if they are available since there may be code or comments which users should not see prior to processing by Petal. Thus, it is recommended to store your templates in a non-web accessible directory. Personally I prefer to place the directory outside of the web root but you could also use permissions or .htaccess files to control access to the directory. This directory path should go into the $Petal::BASE_DIR global setting or the 'base_dir' argument for the <b>new()</b> constructor.</p> <h3>Template naming</h3>
<p>Petal is indifferent about the name of the template files. Personally, I like to name my templates with the .tmpl extension to help myself and designers distinguish templates from static html. Some GUI editors, though, will not open files without a htm/html extension (esp. under Windows).</p> <h3>Fixing invalid templates (Is this XML well-formed?)</h3>
<p>If you are getting a parse_error when trying to process your template, you will need to clean up your XHTML template in order for Petal to process it. Two tools will be of great assistance in taking the step towards better standards compliance--HTML Tidy (&lt;http://tidy.sf.net&gt;) and xmllint. In addition, you can use the page validation services at W3C (&lt;http://validator.w3.org/&gt;). Alternatively, you could use the Petal::Parser::HTB module which will parse non well-formed HTML documents using HTML::TreeBuilder.</p>
<p>HTML Tidy will rewrite your document into valid XHTML and, if requested, even replace legacy formatting tags with their CSS counterparts. You can safely ignore the warnings about proprietary attributes. Be sure to read the output of what HTML Tidy is doing or else you may find it removing important tags which it thinks are empty or invalid (e.g., inline elements outside of a block). One of the important options that should be set is output_xhtml (-asxhtml from the command-line). Here's an example of how to use it (see the documentation for complete details):</p>

<pre>  tidy --asxhtml original_file.html &gt; new_file.html
</pre>
<p>Once your document is well-formed, you can use xmllint to do day-to-day checking that it stays well-formed without having to wade through the warnings that HTML Tidy will generate about proprietary attributes. The following command will check that a document is well-formed:</p>

<pre>  xmllint --noout &lt;filename&gt;
</pre>
<p>To prevent errors about undefined namespace prefix, be sure to include these in your template like so:</p>

<pre>  &lt;html xmlns=&quot;http://www.w3.org/1999/xhtml&quot;
   xmlns:petal=&quot;http://purl.org/petal/1.0/&quot;
   xmlns:metal=&quot;http://xml.zope.org/namespaces/metal&quot;&gt;
</pre>
<p>You may receive errors from xmllint about unknown entities such as &amp;nbsp;. These can be safely ignored, though you can use the numeric version &amp;#160; instead to keep xmllint happy. If you find a way to suppress these warnings, please let us know. In the meantime, you can pass the output through grep to ignore these bogus warnings:.</p>

<pre>  xmllint --noout  tmpl/contact_info.tmpl &gt;&amp; grep -v 'Entity'
</pre>
<p>Now you have no excuse for not creating well-formed XHTML documents.</p> <h3>Passing a hashreference to Petal::process</h3>
<p>An effective way to collate data to send to the Petal process command is via a hash reference. Used as follows, this technique allows you to build up your data to be passed to the template slowly:</p>

<pre>  my $hash = { string =&gt; 'Three', 'number' =&gt; 3 };
  $hash-&gt;{'foo'} = &quot;bar&quot;;
  my $template = new Petal ( 'test.tmpl' );
  my $html = $template-&gt;process($hash);
  # Output the results
  print &quot;Content-type: text/html\n\n&quot;;
  print $html;
</pre> <h3>Basic loops with tal:repeat</h3>
<p>One way to use tal:repeat is to create an a reference to an array of anonymous hashes. Here is an example:</p>

<pre>  my $array_ref= [
    { firstname=&gt;&quot;David&quot;,
      surname=&gt;&quot;Lloyd&quot;
    },
    { firstname=&gt;&quot;Susan&quot;,
      surname=&gt;&quot;Jones&quot;
    }
  ];
</pre>
<p>With this array you can use the tal:repeat structure. Let's say you have this template - this is a snippet so don't forget the proper name space declarations and such:</p>

<pre>  &lt;table&gt;
  &lt;tr&gt;
    &lt;th&gt;First Name&lt;/th&gt;
    &lt;th&gt;Last Name&lt;/th&gt;
  &lt;/tr&gt;
  
  &lt;tr tal:repeat=&quot;name names/list_of_names&quot;&gt;
    &lt;td tal:content=&quot;name/firstname&quot;&gt;First Name&lt;/td&gt;
    &lt;td tal:content=&quot;name/lastname&quot;&gt;Last Name&lt;/td&gt;
  &lt;/tr&gt;
  &lt;/table&gt;
</pre>
<p>If you processed that template and the method call &quot;list_of_names&quot; returned an array reference as described above, you'd get:</p>

<pre>  &lt;table&gt;
  &lt;tr&gt;
    &lt;th&gt;First Name&lt;/th&gt;
    &lt;th&gt;Last Name&lt;/th&gt;
  &lt;/tr&gt;
  
  &lt;tr&gt;
    &lt;td&gt;David&lt;/td&gt;
    &lt;td&gt;Lloyd&lt;/td&gt;
  &lt;/tr&gt;
  
  &lt;tr&gt;
    &lt;td&gt;Susan&lt;/td&gt;
    &lt;td&gt;Jones&lt;/td&gt;
  &lt;/tr&gt;
  &lt;/table&gt;
</pre>
<p>So, in a tal:repeat construct:</p>

<pre>  tal:repeat=&quot;tal_variable_name EXPRESSION&quot;
</pre>
<p>tal_variable_name is the name of the variable you use in your tal template to refer to each row of data you are looping through.</p>
<p>EXPRESSION should return an array reference, where each row is an anonymous hash, array, scalar or object.</p>
<p>You can then refer to the members of the anonymous hash like this:</p>

<pre>   &quot;$tal_variable_name/key_from_hash&quot;
</pre> <h2>INTERMEDIATE TIPS</h2> <h3>Assigning attributes (submitted by Warren Smith)</h3>
<p>Up until now, if I wanted to use petal to pre-select an item in a selectbox, I would have to do each item twice, like so:</p>

<pre>  &lt;select&gt;
    &lt;div petal:repeat=&quot;option options&quot;&gt;
      &lt;option petal:condition=&quot;true: option/selected&quot; petal:attributes=&quot;value option/value&quot; petal:content=&quot;option/label&quot; selected=&quot;selected&quot;&gt;Option 1&lt;/option&gt;
      &lt;option petal:condition=&quot;false: option/selected&quot; petal:attributes=&quot;value option/value&quot; petal:content=&quot;option/label&quot;&gt;Option 2&lt;/option&gt;
    &lt;/div&gt;
  &lt;/select&gt;
  $VAR1 = [
          { value =&gt; 1, label =&gt; 'Option 1', selected =&gt; 1 },
          { value =&gt; 2, label =&gt; 'Option 2', selected =&gt; 0 },
          { value =&gt; 4, label =&gt; 'Option 3', selected =&gt; 0 },
  ];
</pre>
<p>After reading the Petal source, I found that if you use petal:attributes to assign an attribute an undefined value, the attribute gets omitted, thus the above code can be replaced with the simpler version below:</p>

<pre>  &lt;select&gt;
    &lt;option petal:attributes=&quot;value option/value; selected option/selected&quot; petal:content=&quot;option/label&quot;&gt;Option 1&lt;/option&gt;
  &lt;/select&gt;
  $VAR1 = [
          { value =&gt; 1, label =&gt; 'Option 1', selected =&gt; 1 },
          { value =&gt; 2, label =&gt; 'Option 2' },
          { value =&gt; 4, label =&gt; 'Option 3' },
  ];
</pre>
<p>It turns out that although not documented in Petal's documentation, this behavior is part of the TAL specification:</p>

<pre>         http://www.zope.org/Wikis/DevSite/Projects/ZPT/TAL
</pre>
<p>Thanks to Fergal Daly for his knowledge of the TAL specification.</p> <h3>Generating even/odd rows (submitted by Warren Smith)</h3>
<p>I developed a decode: modifier that works similar to Oracle's decode statement. It provides an if/then/else construct and is part of the Petal::Utils collection of modifiers. Using decode, it is possible to make even/odd rows of a table different classes, which allows you to do things like alter color, font-size, etc, is relatively easy.</p>
<p>Example:</p>

<pre>  &lt;table&gt;
    &lt;tr tal:repeat=&quot;emp employees&quot; tal:attr=&quot;class decode: repeat/even 1 'even' 'odd'&quot;&gt;
      &lt;td tal:content=&quot;emp/name&quot;&gt;Employee Name&lt;/td&gt;
      ...
    &lt;/tr&gt;
  &lt;/table&gt;
</pre>
<p>See Petal::Utils for more information.</p>
<p>Alternatively, this can be done entirely with TAL (contributed by Jonathan Vanasco):</p>

<pre>  &lt;div tal:repeat=&quot;row rows&quot;&gt;
          &lt;tag tal:omit-tag=&quot;string:1&quot; tal:condition=&quot;repeat/even&quot;&gt;&lt;tag
  tal:define=&quot;rowClass string:rowEven&quot; tal:omit-tag=&quot;string:1&quot;/&gt;&lt;/tag&gt;
          &lt;tag tal:omit-tag=&quot;string:1&quot; tal:condition=&quot;repeat/odd&quot;&gt;&lt;tag
  tal:define=&quot;rowClass string:rowOdd&quot; tal:omit-tag=&quot;string:1&quot;/&gt;&lt;/tag&gt;
          &lt;div
                  tal:attributes=&quot;class rowClass&quot;
          &gt;
          This will use either the rowEven or rowOdd class. All of the 'tag'
  elements are omitted on render. This uses a nested define tag in a
  condition tag, because define precedes condition in order of operations.
          &lt;/div&gt;
  &lt;div&gt;
</pre>
<p>The simplest way to do odd/even rows may to duplicate the code entirely for each type or row, though this may cause maintenance headaches:</p>

<pre>  &lt;table&gt;
    &lt;tr tal:repeat=&quot;emp employees&quot;&gt;
      &lt;td tal:condition=&quot;repeat/odd&quot; class=&quot;odd&quot; tal:content=&quot;emp/name&quot;&gt;Employee Name&lt;/td&gt;
      &lt;td tal:condition=&quot;repeat/even&quot; class=&quot;even&quot; tal:content=&quot;emp/name&quot;&gt;Employee Name&lt;/td&gt;
      ...
    &lt;/tr&gt;
  &lt;/table&gt;
</pre> <h2>ADVANCED</h2> <h3>Invoking methods on objects</h3>
<p>Petal supports the ability to call an object's methods if passed in to Petal::process via the %hash. Say you wish to check whether a particular record is contained in a recordset returned from an SQL query. Using OO-Perl techniques, you could use the following technique as described by Jean-Michel:</p>
<ul> <li>all your records are hashrefs which come from some database</li> <li>you have a list of them to display</li>
</ul>
<p>Let's say that the database table looks like this:</p>
<p>Raters (id, first_name, last_name, relation, phone, email)</p>
<p>You could bless each record into a package as is:</p>

<pre>    use MyApplication::Record::Rater;
    my @records = complicated_query_somewhere_else();
    bless $_, &quot;MyApplication::Record::Rater&quot; for (@records);
    $hash-&gt;{'records'} = \@records;
</pre>
<p>Your module could look like that:</p>

<pre>    package MyApplication::Record::Rater;
    use strict;
    use warnings;
    use CGI;
    use Carp;
    sub is_current_id
    {
        my $self = shift;
        my $cgi  = CGI-&gt;new;
        my $id = $cgi-&gt;param ('rater.id');
        return unless (defined $id and $id and $id =~ /^\d+$/);
        return $id == $self-&gt;{id};
    }
    1;
</pre>
<p>Then on top of your existing data, you have a method which you can call from Petal, i.e.</p>

<pre>    &lt;ul petal:repeat=&quot;record records&quot;&gt;
      &lt;li petal:condition=&quot;true:record/is_current_id&quot; petal:content=&quot;string: Current id = $record/id&quot;&gt;Current id&lt;/li&gt;
    &lt;/ul&gt;
</pre>
<p>This trick can also be used when you have foreign keys in database fields.</p>
<p>&lt;fictious_scenario&gt;</p>
<p>For example, let's imagine that you have a column called 'friend_id'. It references another 'rater' which is supposed to be a friend of that person.</p>
<p>You could define the following subroutine:</p>

<pre>    # give me the friend record for that person
    sub friend
    {
        my $self = shift;
        my $friend_id = $self-&gt;{friend_id};
        my $sql = 'select * from rater where id = ?';
        my $sth = $::DBH_CONNECTION-&gt;prepare_cached ($sql);
        $sth-&gt;execute ($friend_id);
        my $hash = $sth-&gt;fetchrow_hashref;
        return unless (defined $hash);
        bless $hash, &quot;MyApplication::Record::Rater&quot;;
        return $hash;
    }
</pre>
<p>Then in your template, you could do:</p>

<pre>  &lt;div petal:if=&quot;true:rater/friend&quot;&gt;
    Your friend is: &lt;span petal:content=&quot;string: $rater/friend/first_name $rater/friend/last_name&quot;&gt;First Last&lt;/span&gt;
  &lt;/div&gt;
</pre>
<p>&lt;/fictious_scenario&gt;</p>
<p>Thanks to Jean-Michel Hiver for this tip.</p>
<p>If you are doing a lot of database manipulation via Petal, you probably should consider an object-relational mapping library . Personally, I recommend Class::DBI. There is a list of many of these tools at Perl Object Oriented Persistence (&lt;http://poop.sourceforge.net/&gt;).</p> <h3>Using CGI.pm to build forms</h3>
<p>Calling the HTML generating methods of CGI.pm from the Petal template provides an extremely simple means to develop forms. For example, the ususal ratnest of loops used to populate a checkbox group can be replaced by the simple and elegant construct below. You can put in a dummy checkbox to give the HTML designer something to look at. Be sure to call CGI with the -compile option as follows:</p>

<pre>  use CGI qw(-compile [:all]);
  $hash-&gt;{'query'} = new CGI;
  $hash-&gt;{'choices'} = [1, 2, 3, 4];
  &lt;span petal:replace=&quot;query/checkbox_group 'Choices' choices '' 'true'&quot;&gt;
    &lt;input name=&quot;Choices&quot; type=&quot;checkbox&quot; value=&quot;test&quot;&gt;Test&lt;/input&gt;
  &lt;/span&gt;
</pre>
<p>Thanks to Kurt Stephens for this tip.</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>All code examples in these files are hereby placed into the public domain. You are permitted and encouraged to use this code in your own programs for fun or for profit as you see fit. A simple comment in the code giving credit would be courteous but is not required.</p> <h2>AUTHOR</h2>
<p>William McKee &lt;william@knowmad.com&gt;.</p>
<p>Thanks to the following contributors: Jean-Michel Hiver, Kurt Stephens, Warren Smith, Fergal Daly.</p> <h2>SEE ALSO</h2>
<p>Petal, Petal::Utils, the test file t/084_Cookbook.t and the test template t/data/cookbook.html.</p>
