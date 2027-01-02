---
title: "Gedcom(3)"
name: "gedcom"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom/"
description: "Gedcom – a module to manipulate GEDCOM genealogy files"
---

<p>Gedcom – a module to manipulate GEDCOM genealogy files</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom;
  my $ged = Gedcom-&gt;new;
  my $ged = Gedcom-&gt;new($gedcom_file);
  my $ged = Gedcom-&gt;new(grammar_version =&gt; "5.5.1",
                        gedcom_file     =&gt; $gedcom_file,
                        read_only       =&gt; 1,
                        callback        =&gt; $cb);
  my $ged = Gedcom-&gt;new(grammar_file =&gt; "gedcom-5.5.grammar",
                        gedcom_file  =&gt; $gedcom_file);
  return unless $ged-&gt;validate;
  my $xref = $self-&gt;resolve_xref($value);
  $ged-&gt;resolve_xrefs;
  $ged-&gt;unresolve_xrefs;
  $ged-&gt;normalise_dates;
  my %xrefs = $ged-&gt;renumber;
  $ged-&gt;order;
  $ged-&gt;set_encoding("utf-8");
  $ged-&gt;write($new_gedcom_file, $flush);
  $ged-&gt;write_xml($new_xml_file);
  my @individuals = $ged-&gt;individuals;
  my @families = $ged-&gt;families;
  my $me = $ged-&gt;get_individual("Paul Johnson");
  my $xref = $ged-&gt;next_xref("I");
  my $record = $ged-&gt;add_header;
                     add_submitter
                     add_individual
                     add_family
                     add_note
                     add_repository
                     add_source
                     add_trailer
  my $source = $ged-&gt;get_source("S1");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides for manipulation of GEDCOM files. GEDCOM is a format for storing genealogical information designed by The Church of Jesus Christ of Latter-Day Saints (http://www.lds.org). Information about GEDCOM used to be available as a zip file at ftp://gedcom.org/pub/genealogy/gedcom/gedcom55.zip. That may still be the case, but it seems to be password protected now. However, the document in that archive seems to be available in a somewhat more accessible format at https://chronoplexsoftware.com/gedcomvalidator/gedcom/gedcom-5.5.pdf.</p>
<p>Requirements:</p>

<pre>  Perl 5.005 or later
  ActivePerl5 Build Number 520 or later has been reported to work
</pre>
<p>Optional Modules:</p>

<pre>  Date::Manip.pm       to work with dates
  Text::Soundex.pm     to use soundex
  Parse::RecDescent.pm to use lines2perl
  Roman.pm             to use the LifeLines function roman from lines2perl
</pre>
<p>The GEDCOM format is specified in a grammar file (gedcom-5.5.grammar). Gedcom.pm parses the grammar which is then used to validate and allow manipulation of the GEDCOM file. I have only used Gedcom.pm with versions 5.5 and 5.5.1 of the GEDCOM grammar, which I had to modify slightly to correct a few errors. The advantage of this approach is that Gedcom.pm should be useful if the GEDCOM grammar is ever updated. It also made the software easier to write, and probably more dependable too. I suppose this is the virtue of laziness shining through.</p>
<p>The vice of laziness is also shining brightly - I need to document how to use this module in much greater detail. This is happening - this release has more documentation than the previous ones - but if you would like information feel free to send me mail or better still, ask on the mailing list.</p>
<p>This module provides some functions which work over the entire GEDCOM file, such as reformatting dates, renumbering entries and ordering the entries. It also allows access to individuals, and then to relations of individuals, for example sons, siblings, spouse, parents and so forth.</p>
<p>The distribution includes a lines2perl program to convert LifeLines programs to Perl. The program works, but it has a few rough edges, and some missing functionality. I'll be working on it when it hits the top of my TODO list.</p>
<p>There is now an option for read only access to the GEDCOM file. Actually, this doesn't stop you changing or writing the file, but it does parse the GEDCOM file lazily, meaning that only those portions of the GEDCOM file which are needed will be read. This can provide a substantial saving of time and memory providing that not too much of the GEDCOM file is read. If you are going to read the whole GEDCOM file, this mode is less efficient unless you do some manual housekeeping.</p>
<p>Should you find this software useful, or if you make changes to it, or if you would like me to make changes to it, please send me mail. I would like to have some sort of an idea of the use this software is getting. Apart from being of interest to me, this will guide my decisions when I feel the need to make changes to the interface.</p>
<p>There is a low volume mailing list available for discussing the use of Perl in conjunction with genealogical work. This is an appropriate forum for discussing Gedcom.pm and if you use or are interested in this module I would encourage you to join the list. To subscribe send an empty message to perl-gedcom-subscribe@perl.org.</p>
<p>To store my genealogy I wrote a syntax file (gedcom.vim) and used vim (http://www.vim.org) to enter the data, and Gedcom.pm to validate and manipulate it. I find this to be a nice solution.</p> <h2>GETTING STARTED</h2>
<p>This space is reserved for something of a tutorial. If you learn best by looking at examples, take a look at the test directory, <i>t</i>. The most simple test is <i>birthdates.t</i>.</p>
<p>The first thing to do is to read in the GEDCOM file. At its most simple, this will involve a statement such as</p>

<pre>  my $ged = Gedcom-&gt;new($gedcom_file);
</pre>
<p>It is now possible to access the records within the GEDCOM file. Each individual and family is a record. Records can contain other records. For example, an individual is a record. The birth information is a sub-record of the individual, and the date of birth is a sub-record of the birth record.</p>
<p>Some records, such as the birth record, are simply containers for other records. Some records have a value, such as the date record, whose value is a date. This is all defined in the GEDCOM standard.</p>
<p>To access an individual use a statement such as</p>

<pre>  my $i = $ged-&gt;get_individual(&quot;Paul Johnson&quot;);
</pre>
<p>To access information about the individual, use a function of the same name as the GEDCOM tag, or its description. Tags and descriptions are listed at the head of Gedcom.pm. For example</p>

<pre>  for my $b ($i-&gt;birth) {
  }
</pre>
<p>will loop through all the birth records in the individual. Usually there will only be one such record, but there may be zero, one or more. Calling the function in scalar context will return only the first record.</p>

<pre>  my $b = $i-&gt;birth;
</pre>
<p>But the second record may be returned with</p>

<pre>  my $b = $i-&gt;birth(2);
</pre>
<p>If the record required has a value, for example</p>

<pre>  my $n = $i-&gt;name;
</pre>
<p>then the value is returned, in this case the name of the individual. If there is no value, as is the case for the birth record, then the record itself is returned. If there is a value, but the record itself is required, then the <b>get_record()</b> function can be used.</p>
<p>Information must be accessed through the GEDCOM structure so, for example, the birthdate is accessed via the date record from the birth record within an individual.</p>

<pre>  my $d = $b-&gt;date;
</pre>
<p>Be aware that if you access a record in scalar context, but there is no such record, then undef is returned. In this case, $d would be undef if $b had no date record. This is another reason why looping through records is a nice solution, all else being equal.</p>
<p>Access to values can also be gained through the <b>get_value()</b> function. This is a preferable solution where it is necessary to work down the GEDCOM structure. For example</p>

<pre>  my $bd = $i-&gt;get_value(&quot;birth date&quot;);
  my $bd = $i-&gt;get_value(qw(birth date));
</pre>
<p>will both return an individual's birth date or undef if there is none. And</p>

<pre>  my @bd = $i-&gt;get_value(&quot;birth date&quot;);
</pre>
<p>will return all the birth dates. The second birth date, if there is one, is</p>

<pre>  my $bd2 = $i-&gt;get_value([&quot;birth&quot;, 2], &quot;date&quot;);
</pre>
<p>Using the <b>get_record()</b> function in place of the <b>get_value()</b> function, in all cases will return the record rather than the value.</p>
<p>All records are of a type derived from Gedcom::Item. Individuals are of type Gedcom::Individual. Families are of type Gedcom::Family. Events are of type Gedcom::Event. Other records are of type Gedcom::Record which is the base type of Gedcom::Individual, Gedcom::Family and Gedcom::Event.</p>
<p>As individuals are of type Gedcom::Individual, the functions in Gedcom::Individual.pm are available. These allow access to relations and other information specific to individuals, for example</p>

<pre>  my @sons = $i-&gt;sons;
</pre>
<p>It is possible to get all the individuals in the GEDCOM file as</p>

<pre>  my @individuals = $ged-&gt;individuals;
</pre>
<p>So putting everything together, here is a little program which will print out the names and birthdates of everyone in a GEDCOM file specified on the command line.</p>

<pre>  #!/bin/perl -w
  use strict;
  use Gedcom;
  my $ged = Gedcom-&gt;new(shift);
  for my $i ($ged-&gt;individuals) {
      for my $bd ($i-&gt;get_value(&quot;birth date&quot;)) {
          print $i-&gt;name, &quot; was born on $bd\n&quot;;
      }
  }
</pre> <h2>HASH MEMBERS</h2>
<p>I have not gone the whole hog with data encapsulation and such within this module. Maybe I should have done. Maybe I will. For now though, the data is accessible though hash members. This is partly because having functions to do this is a little slow, especially on my old DECstation, and partly because of laziness again. I'm not too sure whether this is good or bad laziness yet. Time will tell no doubt.</p>
<p>As of version 1.05, you should be able to access all the data through functions, and as of version 1.10 write access is available. I have a faster machine now.</p>
<p>Some of the more important hash members are:</p> <h3>$ged-&gt;{grammar}</h3>
<p>This contains the GEDCOM grammar.</p>
<p>See Gedcom::Grammar.pm for more details.</p> <h3>$ged-&gt;{record}</h3>
<p>This contains the top level gedcom record. A record contains a number of items. Each of those items are themselves records. This is the way in which the hierarchies are modelled.</p>
<p>If you want to get at the data in the gedcom object, this is where you start.</p>
<p>See Gedcom::Record.pm for more details.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $ged = Gedcom-&gt;new;
  my $ged = Gedcom-&gt;new($gedcom_file);
  my $ged = Gedcom-&gt;new(grammar_version =&gt; &quot;5.5.1&quot;,
                        gedcom_file     =&gt; $gedcom_file,
                        read_only       =&gt; 1,
                        callback        =&gt; $cb);
  my $ged = Gedcom-&gt;new(grammar_file =&gt; &quot;gedcom-5.5.grammar&quot;,
                        gedcom_file  =&gt; $gedcom_file);
</pre>
<p>Create a new gedcom object.</p>
<p>gedcom_file is the name of the GEDCOM file to parse. If you do not supply a gedcom_file parameter then you will get an empty Gedcom object, empty that is apart from a few mandatory records.</p>
<p>You may optionally pass grammar_version as the version number of the GEDCOM grammar you want to use. There are two versions available, 5.5 and 5.5.1. If you do not specify a grammar version, you may specify a grammar file as grammar_file. Usually, you will do neither of these, and in this case the grammar version will default to the latest full available version, currently 5.5. 5.5.1 is only a draft, but it is available if you specify it.</p>
<p>The read_only parameter indicates that the Gedcom data structure will be used primarily for read_only operations. In this mode the GEDCOM file is read lazily, such that whenever possible the Gedcom records are not read until they are needed. This can save on both memory and CPU usage, provided that not too much of the GEDCOM file is needed. If the whole of the GEDCOM file needs to be read, for example to validate it, or to write it out in a different format, then this option should not be used.</p>
<p>When using the read_only option an index file is kept which can also speed up operations. It's usage should be transparent, but will require write access to the directory containing the GEDCOM file. If you access individuals only by their xref (eg I20) then the index file will allow only the relevant parts of the GEDCOM file to be read.</p>
<p>With or without the read_only option, the GEDCOM file is accessed in the same fashion and the data structures can be changed. In this respect, the name read_only is not particularly accurate, but since changing the Gedcom data will generally mean that the data will be written which means that the data will first be read, the read_only option is generally useful when the data will not be written and when not all the data will be read. You may find it useful to experiment with this option and check the amount of CPU time and memory that your application uses. You may also need to read this paragraph a few times to understand it. Sorry.</p>
<p>callback is an optional reference to a subroutine which will be called at various times while the GEDCOM file (and the grammar file, if applicable) is being read. Its purpose is to provide feedback during potentially long operations. The subroutine is called with five arguments:</p>

<pre>  my ($title, $txt1, $txt2, $current, $total) = @_;
  $title is a brief description of the current operation
  $txt1 and $txt2 provide more information on the current operation
  $current is the number of operations performed
  $total is the number of operations that need to be performed
</pre>
<p>If the subroutine returns false, the operation is aborted.</p> <h3>set_encoding</h3>
<pre>  $ged-&gt;set_encoding(&quot;utf-8&quot;);
</pre>
<p>Valid arguments are &quot;ansel&quot; and &quot;utf-8&quot;. Defaults to &quot;ansel&quot; but is set to &quot;utf-8&quot; if the GEDCOM data was read from a file which was deemed to contain UTF-8, either due to the presence of a BOM or as specified by a CHAR item.</p>
<p>Set the encoding for the GEDCOM file. Calling this directly doesn't alter the CHAR item, but does affect the way in which files are written.</p> <h3>write</h3>
<pre>  $ged-&gt;write($new_gedcom_file, $flush);
</pre>
<p>Write out the GEDCOM file.</p>
<p>Takes the name of the new GEDCOM file, and whether or not to indent the output according to the level of the record. $flush defaults to false, but the new file name must be specified.</p> <h3>write_xml</h3>
<pre>  $ged-&gt;write_xml($new_xml_file);
</pre>
<p>Write the GEDCOM file as XML.</p>
<p>Takes the name of the new GEDCOM file.</p>
<p>Note that this function is experimental. The XML output doesn't conform to any standard; it's just me trying to turn the GEDCOM format into sensible XML.</p> <h3>collect_xrefs</h3>
<pre>  $ged-&gt;collect_xrefs($callback);
</pre>
<p>Collect all the xrefs into a data structure ($ged-&gt;{xrefs}) for easy location. $callback is not used yet.</p>
<p>Called by <b>new()</b>.</p> <h3>resolve_xref</h3>
<pre>  my $xref = $self-&gt;resolve_xref($value);
</pre>
<p>Return the record $value points to, or undef.</p> <h3>resolve_xrefs</h3>
<pre>  $ged-&gt;resolve_xrefs($callback);
</pre>
<p>Changes all xrefs to reference the record they are pointing to. Like changing a soft link to a hard link on a Unix filesystem. $callback is not used yet.</p> <h3>unresolve_xrefs</h3>
<pre>  $ged-&gt;unresolve_xrefs($callback);
</pre>
<p>Changes all xrefs to name the record they contained. Like changing a hard link to a soft link on a Unix filesystem. $callback is not used yet.</p> <h3>validate</h3>
<pre>  return unless $ged-&gt;validate($callback);
</pre>
<p>Validate the Gedcom object. This performs a number of consistency checks, but could do even more. $callback is not properly used yet.</p>
<p>Any errors found are given out as warnings. If this is unwanted, use $SIG{__WARN__} to catch the warnings.</p>
<p>Returns true iff the Gedcom object is valid.</p> <h3>normalise_dates</h3>
<pre>  $ged-&gt;normalise_dates;
  $ged-&gt;normalise_dates(&quot;%A, %E %B %Y&quot;);
</pre>
<p>Change all recognised dates into a consistent format. This routine uses Date::Manip to do the work, so you can look at its documentation regarding formats that are recognised and % sequences for the output.</p>
<p>Optionally takes a format to use for the output. The default is currently &quot;%A, %E %B %Y&quot;, but I may change this, as it seems that some programs don't like that format.</p> <h3>renumber</h3>
<pre>  $ged-&gt;renumber;
  my %xrefs = $ged-&gt;renumber(INDI =&gt; 34, FAM =&gt; 12, xrefs =&gt; [$xref1, $xref2]);
</pre>
<p>Renumber all the records.</p>
<p>Optional parameters are:</p>

<pre>  tag name =&gt; last used number (defaults to 0)
  xrefs    =&gt; list of xrefs to renumber first
</pre>
<p>As a record is renumbered, it is assigned the next available number. The husband, wife, children, parents and siblings are then renumbered in that order. This helps to ensure that families are numerically close together.</p>
<p>The hash returned is the updated hash that was passed in.</p> <h3>sort_sub</h3>
<pre>  $ged-&gt;order($ged-&gt;sort_sub);
</pre>
<p>Default ordering subroutine.</p>
<p>The sort is by record type in the following order: HEAD, SUBM, INDI, FAM, NOTE, TRLR, and then by xref within the type.</p> <h3>order</h3>
<pre>  $ged-&gt;order;
  $ged-&gt;order($order_sub);
</pre>
<p>Order all the records. Optionally provide a sort subroutine.</p>
<p>This orders the entries within the Gedcom object, which will affect the order in which they are written out. The default sort function is Gedcom::sort_sub. You will need to ensure that the HEAD record is first and that the TRLR record is last.</p> <h3>individuals</h3>
<pre>  my @individuals = $ged-&gt;individuals;
</pre>
<p>Return a list of all the individuals.</p> <h3>families</h3>
<pre>  my @families = $ged-&gt;families;
</pre>
<p>Return a list of all the families.</p> <h3>get_individual</h3>
<pre>  my $me = $ged-&gt;get_individual(&quot;Paul Johnson&quot;);
</pre>
<p>Return a list of all individuals matching the specified name.</p>
<p>There are thirteen matches performed, in decreasing order of exactitude. This means that the more likely matches are at the head of the list.</p>
<p>In scalar context return the first match found.</p>
<p>The matches are:</p>

<pre>   1 - Xref
   2 - Exact
   3 - On word boundaries
   4 - Anywhere
   5 - Exact, case insensitive
   6 - On word boundaries, case insensitive
   7 - Anywhere, case insensitive
   8 - Names in any order, on word boundaries
   9 - Names in any order, anywhere
  10 - Names in any order, on word boundaries, case insensitive
  11 - Names in any order, anywhere, case insensitive
  12 - Soundex code
  13 - Soundex of name
</pre> <h3>next_xref</h3>
<pre>  my $xref = $ged-&gt;next_xref(&quot;I&quot;);
</pre>
<p>Return the next available xref with the specified prefix.</p> <h3>add_record</h3>
<pre>       add_header
       add_submitter
       add_individual
       add_family
       add_note
       add_repository
       add_source
       add_trailer
</pre>
<p>Create and return a new record of the specified type.</p>
<p>Normally you will not want to pass any arguments to the function. Those functions which have an xref (ie not header or trailer) accept an optional first argument { xref =&gt; $x } which will use $x as the xref rather than letting the module automatically choose the xref.</p>
<p>add_note also accepts an optional second argument which is the text to be used on the first line of the note.</p> <h3>get_record</h3>
<pre>       get_header
       get_submitter
       get_family
       get_note
       get_repository
       get_source
       get_trailer
</pre>
<p>Return all records of the specified type. In scalar context just return the first record. If a parameter is passed in, just return records of that xref.</p> <h2>LICENCE</h2>
<p>Copyright 1998-2019, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: http://www.pjcj.net</p>
