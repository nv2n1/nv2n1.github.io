---
title: "Perl::Critic::Violation(3)"
name: "perl-critic-violation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-violation/"
description: "Perl::Critic::Violation – A violation of a Policy found in some source code."
---

<p>Perl::Critic::Violation – A violation of a Policy found in some source code.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PPI;
  use Perl::Critic::Violation;
  my $elem = $doc-&gt;child(0);      # $doc is a PPI::Document object
  my $desc = 'Offending code';    # Describe the violation
  my $expl = [1,45,67];           # Page numbers from PBP
  my $sev  = 5;                   # Severity level of this violation
  my $vio  = Perl::Critic::Violation-&gt;new($desc, $expl, $node, $sev);</code></pre><h2>DESCRIPTION</h2>
<p>Perl::Critic::Violation is the generic representation of an individual Policy violation. Its primary purpose is to provide an abstraction layer so that clients of Perl::Critic don't have to know anything about PPI. The &quot;violations&quot; method of all Perl::Critic::Policy subclasses must return a list of these Perl::Critic::Violation objects.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( $description, $explanation, $element, $severity )&quot;</dt> 
<dd>Returns a reference to a new &quot;Perl::Critic::Violation&quot; object. The arguments are a description of the violation (as string), an explanation for the policy (as string) or a series of page numbers in PBP (as an ARRAY ref), a reference to the PPI element that caused the violation, and the severity of the violation (as an integer).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>description()</dt> 
<dd>Returns a brief description of the specific violation. In other words, this value may change on a per violation basis.</dd> 
<dt>explanation()</dt> 
<dd>Returns an explanation of the policy as a string or as reference to an array of page numbers in PBP. This value will generally not change based upon the specific code violating the policy.</dd> 
<dt>location()</dt> 
<dd>Don't use this method. Use the line_number(), logical_line_number(), column_number(), visual_column_number(), and logical_filename() methods instead. <p>Returns a five-element array reference containing the line and real &amp; virtual column and logical numbers and logical file name where this Violation occurred, as in PPI::Element.</p> </dd> 
<dt>line_number()</dt> 
<dd>Returns the physical line number that the violation was found on.</dd> 
<dt>logical_line_number()</dt> 
<dd>Returns the logical line number that the violation was found on. This can differ from the physical line number when there were &quot;#line&quot; directives in the code.</dd> 
<dt>column_number()</dt> 
<dd>Returns the physical column that the violation was found at. This means that hard tab characters count as a single character.</dd> 
<dt>visual_column_number()</dt> 
<dd>Returns the column that the violation was found at, as it would appear if hard tab characters were expanded, based upon the value of &quot;tab_width [ $width ]&quot; in PPI::Document.</dd> 
<dt>filename()</dt> 
<dd>Returns the path to the file where this Violation occurred. In some cases, the path may be undefined because the source code was not read directly from a file.</dd> 
<dt>logical_filename()</dt> 
<dd>Returns the logical path to the file where the Violation occurred. This can differ from filename() when there was a &quot;#line&quot; directive in the code.</dd> 
<dt>severity()</dt> 
<dd>Returns the severity of this Violation as an integer ranging from 1 to 5, where 5 is the &quot;most&quot; severe.</dd> 
<dt>sort_by_severity( @violation_objects )</dt> 
<dd>If you need to sort Violations by severity, use this handy routine:  <pre>    @sorted = Perl::Critic::Violation::sort_by_severity(@violations);
    </pre> </dd> 
<dt>sort_by_location( @violation_objects )</dt> 
<dd>If you need to sort Violations by location, use this handy routine:  <pre>    @sorted = Perl::Critic::Violation::sort_by_location(@violations);
    </pre> </dd> 
<dt>diagnostics()</dt> 
<dd>Returns a formatted string containing a full discussion of the motivation for and details of the Policy module that created this Violation. This information is automatically extracted from the &quot;DESCRIPTION&quot; section of the Policy module's POD.</dd> 
<dt>policy()</dt> 
<dd>Returns the name of the Perl::Critic::Policy that created this Violation.</dd> 
<dt>source()</dt> 
<dd>Returns the string of source code that caused this exception. If the code spans multiple lines (e.g. multi-line statements, subroutines or other blocks), then only the line containing the violation will be returned.</dd> 
<dt>element_class()</dt> 
<dd>Returns the PPI::Element subclass of the code that caused this exception.</dd> 
<dt>set_format( $format )</dt> 
<dd>Class method. Sets the format for all Violation objects when they are evaluated in string context. The default is '%d at line %l, column %c. %e'. See &quot;OVERLOADS&quot; for formatting options.</dd> 
<dt>get_format()</dt> 
<dd>Class method. Returns the current format for all Violation objects when they are evaluated in string context.</dd> 
<dt>to_string()</dt> 
<dd>Returns a string representation of this violation. The content of the string depends on the current value of the $format package variable. See &quot;OVERLOADS&quot; for the details.</dd>
</dl> <h2>OVERLOADS</h2>
<p>Perl::Critic::Violation overloads the &quot;&quot; operator to produce neat little messages when evaluated in string context.</p>
<p>Formats are a combination of literal and escape characters similar to the way &quot;sprintf&quot; works. If you want to know the specific formatting capabilities, look at String::Format. Valid escape characters are:</p>

<pre>    Escape    Meaning
    -------   ----------------------------------------------------------------
    %c        Column number where the violation occurred
    %d        Full diagnostic discussion of the violation (DESCRIPTION in POD)
    %e        Explanation of violation or page numbers in PBP
    %F        Just the name of the logical file where the violation occurred.
    %f        Path to the logical file where the violation occurred.
    %G        Just the name of the physical file where the violation occurred.
    %g        Path to the physical file where the violation occurred.
    %l        Logical line number where the violation occurred
    %L        Physical line number where the violation occurred
    %m        Brief description of the violation
    %P        Full name of the Policy module that created the violation
    %p        Name of the Policy without the Perl::Critic::Policy:: prefix
    %r        The string of source code that caused the violation
    %C        The class of the PPI::Element that caused the violation
    %s        The severity level of the violation
</pre>
<p>Explanation of the %F, %f, %G, %G, %l, and %L formats: Using &quot;#line&quot; directives, you can affect what perl thinks the current line number and file name are; see &quot;Plain Old Comments (Not!)&quot; in perlsyn for the details. Under normal circumstances, the values of %F, %f, and %l will match the values of %G, %g, and %L, respectively. In the presence of a &quot;#line&quot; directive, the values of %F, %f, and %l will change to take that directive into account. The values of %G, %g, and %L are unaffected by those directives.</p>
<p>Here are some examples:</p>

<pre>    Perl::Critic::Violation::set_format(&quot;%m at line %l, column %c.\n&quot;);
    # looks like &quot;Mixed case variable name at line 6, column 23.&quot;
    Perl::Critic::Violation::set_format(&quot;%m near '%r'\n&quot;);
    # looks like &quot;Mixed case variable name near 'my $theGreatAnswer = 42;'&quot;
    Perl::Critic::Violation::set_format(&quot;%l:%c:%p\n&quot;);
    # looks like &quot;6:23:NamingConventions::Capitalization&quot;
    Perl::Critic::Violation::set_format(&quot;%m at line %l. %e. \n%d\n&quot;);
    # looks like &quot;Mixed case variable name at line 6.  See page 44 of PBP.
      Conway's recommended naming convention is to use lower-case words
      separated by underscores.  Well-recognized acronyms can be in ALL
      CAPS, but must be separated by underscores from other parts of the
      name.&quot;
</pre> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
