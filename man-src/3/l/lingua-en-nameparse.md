---
title: "Lingua::EN::NameParse(3)"
name: "lingua-en-nameparse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-nameparse/"
description: "Lingua::EN::NameParse – extract the components of a person or couples full name, from free form text"
---

<p>Lingua::EN::NameParse – extract the components of a person or couples full name, from free form text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::EN::NameParse qw(clean case_surname);
    # optional configuration arguments
    my %args =
    (
        auto_clean      =&gt; 1,
        lc_prefix       =&gt; 1,
        initials        =&gt; 3,
        allow_reversed  =&gt; 1,
        joint_names     =&gt; 0,
        extended_titles =&gt; 0
    );
    my $name = Lingua::EN::NameParse-&gt;new(%args);
    $error = $name-&gt;parse("Estate Of Lt Col AB Van Der Heiden (Hold Mail)");
    unless ( $error )    
    {
        print($name-&gt;report);
        
            Case all             : Estate Of Lt Col AB Van Der Heiden (Hold Mail)
            Case all reversed    : Van Der Heiden, Lt Col AB
            Salutation           : Dear Friend
            Type                 : Mr_A_Smith
            Parsing Error        : 0
            Error description :  : 
            Parsing Warning      : 1
            Warning description  : ;non_matching text found : (Hold Mail)
            
            COMPONENTS
            initials_1           : AB
            non_matching         : (Hold Mail)
            precursor            : Estate Of
            surname_1            : Van Der Heiden
            title_1              : Lt Col        
    
        %name_comps = $name-&gt;components;
        $surname = $name_comps{surname_1}; 
        $correct_casing = $name-&gt;case_all; 
        $correct_casing = $name-&gt;case_all_reversed ; 
        $salutation = $name-&gt;salutation(salutation =&gt; 'Dear',sal_default =&gt; 'Friend')); 
        
        $good_name = clean("Bad Na9me   "); # "Bad Name"
  
        %my_properties = $name-&gt;properties;
        $number_surnames = $my_properties{number}; # 1
    }
    
    $lc_prefix = 0;
    $correct_case = case_surname("DE SILVA-MACNAY",$lc_prefix); # A stand alone function, returns: De Silva-MacNay
    
    $error = $name-&gt;parse("MR AS &amp; D.E. DE LA MARE");
    %my_properties = $name-&gt;properties;
    $number_surnames = $my_properties{number}; # 2</code></pre><h2>DESCRIPTION</h2>
<p>This module takes as input one person's name or a couples name in free format text such as,</p>

<pre>    Mr AB &amp; M/s CD MacNay-Smith
    MR J.L. D'ANGELO
    Estate Of The Late Lieutenant Colonel AB Van Der Heiden
</pre>
<p>and attempts to parse it. If successful, the name is broken down into components and useful functions can be performed such as :</p>

<pre>   converting upper or lower case values to name case (Mr AB MacNay   )
   creating a personalised greeting or salutation     (Dear Mr MacNay )
   extracting the names individual components         (Mr,AB,MacNay   )
   determining the type of format the name is in      (Mr_A_Smith     )
</pre>
<p>If the name(s) cannot be parsed you have the option of cleaning the name(s) of bad characters, or extracting any portion that was parsed and the portion that failed.</p>
<p>This module can be used for analysing and improving the quality of lists of names.</p> <h2>DEFINITIONS</h2>
<p>The following terms are used by NameParse to define the components that can make up a name.</p>

<pre>   Precursor   - Estate of (The Late), Right Honourable ...
   Title       - Mr, Mrs, Ms., Sir, Dr, Major, Reverend ...
   Conjunction - word to separate two names, such as &quot;And&quot; or &amp;
   Initials    - 1-3 letters, each with an optional space and/or dot
   Surname     - De Silva, Van Der Heiden, MacNay-Smith, O'Reilly ...
   Suffix      - Snr., Jnr, III, V ...
</pre>
<p>Refer to the component grammar defined within the code for a complete list of combinations.</p>
<p>'Name casing' refers to the correct use of upper and lower case letters in peoples names, such as Mr AB McNay.</p>
<p>To describe the formats supported by NameParse, a short hand representation of the name is used. The following formats are currently supported :</p>

<pre>    Mr_John_Smith_&amp;_Ms_Mary_Jones
    Mr_A_Smith_&amp;_Ms_B_Jones
    Mr_&amp;Ms_A_&amp;_B_Smith
    Mr_A_&amp;_Ms_B_Smith
    Mr_&amp;_Ms_A_Smith
    Mr_A_&amp;_B_Smith
    John_Smith_&amp;_Mary_Jones
    John_&amp;_Mary_Smith
    A_Smith_&amp;_B_Jones
    Mr_John_Adam_Smith
    Mr_John_A_Smith
    Mr_John_Smith
    Mr_A_Smith
    John_Adam_Smith
    John_A_Smith
    J_Adam_Smith
    John_Smith
    A_Smith
    John
</pre>
<p>Precursors and suffixes may be applied to single names that have a surname</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; method creates an instance of a name object and sets up the grammar used to parse names. This must be called before any of the following methods are invoked. Note that the object only needs to be created ONCE, and should be reused with new input data. Calling &quot;new&quot; repeatedly will significantly slow your program down.</p>
<p>Various setup options may be defined in a hash that is passed as an optional argument to the &quot;new&quot; method. Note that all the arguments are optional. You need to define the combination of arguments that are appropriate for your usage.</p>

<pre>   my %args =
   (
      auto_clean     =&gt; 1,
      lc_prefix      =&gt; 1,
      initials       =&gt; 3,
      allow_reversed =&gt; 1
   );
   my $name = Lingua::EN::NameParse-&gt;new(%args);
</pre>
<dl> 
<dt>auto_clean</dt> 
<dd>When this option is set to a positive value, any call to the &quot;parse&quot; method that fails will attempt to 'clean' the name and then reparse it. See the &quot;clean&quot; method for details. This is useful for dirty data with embedded unprintable or non alphabetic characters.</dd> 
<dt>lc_prefix</dt> 
<dd>When this option is set to a positive value, it will force the &quot;case_all&quot; and &quot;components&quot; methods to lower case the first letter of each word that occurs in the prefix portion of a surname. For example, Mr AB de Silva, or Ms AS von der Heiden.</dd> 
<dt>initials</dt> 
<dd>Allows the user to control the number of letters that can occur in the initials. Valid settings are 1,2 or 3. If no value is supplied a default of 2 is used.</dd> 
<dt>allow_reversed</dt> 
<dd>When this option is set to a positive value, names in reverse order will be processed. The only valid format is the surname followed by a comma and the rest of the name, which can be in any of the combinations allowed by non reversed names. Some examples are: <p>Smith, Mr AB Jones, Jim De Silva, Professor A.B.</p> <p>The program changes the order of the name back to the non reversed format, and then performs the normal parsing. Note that if the name can be parsed, the fact that it's order was originally reversed, is not recorded as a property of the name object.</p> </dd> 
<dt>joint_names</dt> 
<dd>When this option is set to a positive value, joint names are accounted for: <p>Mr_A_Smith_&amp;Ms_B_Jones Mr_&amp;Ms_A_&amp;B_Smith Mr_A_&amp;Ms_B_Smith Mr_&amp;Ms_A_Smith Mr_A_&amp;B_Smith</p> <p>Note that if this option is not specified, than by default joint names are ignored. Disabling joint names speeds up the processing a lot.</p> </dd> 
<dt>extended_titles</dt> 
<dd>When this option is set to a positive value, all combinations of titles, such as Colonel, Mother Superior are used. If this value is not set, only the following titles are accounted for:  <pre>    Mr
    Ms
    M/s
    Mrs
    Miss
    Dr
    Sir
    Dame
    </pre> <p>Note that if this option is not specified, than by default extended titles are ignored. Disabling extended titles speeds up the parsing.</p> </dd>
</dl> <h3>parse</h3>
<pre>    $error = $name-&gt;parse(&quot;MR AC DE SILVA&quot;);
</pre>
<p>The &quot;parse&quot; method takes a single parameter of a text string containing a name. It attempts to parse the name and break it down into the components</p>
<p>Returns an error flag. If the name was parsed successfully, it's value is 0, otherwise a 1. This step is a prerequisite for the following methods.</p> <h3>case_all</h3>
<pre>    $correct_casing = $name-&gt;case_all;
</pre>
<p>The &quot;case_all&quot; method converts the first letter of each component to capitals and the remainder to lower case, with the following exceptions-</p>

<pre>   initials remain capitalised
   surname spelling such as MacNay-Smith, O'Brien and Van Der Heiden are preserved
   - see C&lt;surname_prefs.txt&gt; for user defined exceptions
</pre>
<p>A complete definition of the capitalising rules can be found by studying the case_surname function.</p>
<p>The method returns the entire cased name as text.</p> <h3>case_all_reversed</h3>
<pre>    $correct_casing = $name-&gt;case_all_reversed;
</pre>
<p>The &quot;case_all_reversed&quot; method applies the same type of casing as &quot;case_all&quot;. However, the name is returned as surname followed by a comma and the rest of the name, which can be any of the combinations allowed for a name, except the title. Some examples are: &quot;Smith, John&quot;, &quot;De Silva, A.B.&quot; This is useful for sorting names alphabetically by surname.</p>
<p>The method returns the entire reverse order cased name as text.</p> <h3>components</h3>
<pre>   %my_name = $name-&gt;components;
   $cased_surname = $my_name{surname_1};
</pre>
<p>The &quot;components&quot; method does the same thing as the &quot;case_all&quot; method, but returns the name cased components in a hash. The following keys are used for each component:</p>

<pre>   precursor
   title_1
   title_2
   given_name_1
   given_name_2
   initials_1
   initials_2
   middle_name
   conjunction_1
   conjunction_2
   surname_1
   surname_2
   suffix
</pre>
<p>If a component has no matching data for a given name, it will not appear in the hash</p>
<p>If the name could not be parsed, this method returns null. If you assign the return value to a hash, you should check the error status returned by the &quot;parse&quot; method first. Ohterwise, you will get an odd number of values assigned to the hash.</p> <h3>case_surname</h3>
<pre>   $correct_casing = case_surname(&quot;DE SILVA-MACNAY&quot; [,$lc_prefix]);
</pre>
<p>&quot;case_surname&quot; is a stand alone function that does not require a name object. The input is a text string. An optional input argument controls the casing rules for prefix portions of a surname, as described above in the &quot;lc_prefix&quot; section.</p>
<p>The output is a string converted to the correct casing for surnames. See &quot;surname_prefs.txt&quot; for user defined exceptions</p>
<p>This function is useful when you know you are only dealing with names that do not have initials like &quot;Mr John Jones&quot;. It is much faster than the case_all method, but does not understand context, and cannot detect errors on strings that are not personal names.</p> <h3>surname_prefs.txt</h3>
<p>Some surnames can have more than one form of valid capitalisation, such as MacQuarie or Macquarie. Where the user wants to specify one form as the default, a text file called surname_prefs.txt should be created and placed in the same location as the NameParse module. The text file should contain one surname per line, in the capitalised form you want, such as</p>

<pre>   Macquarie
   MacHado
</pre>
<p>NameParse will still operate if the file does not exist</p> <h3>salutation</h3>
<pre>    $salutation = $name-&gt;salutation(salutation =&gt; 'Dear',sal_default =&gt; 'Friend',sal_type =&gt; 'given_name'));
</pre>
<p>The &quot;salutation&quot; method converts a name into a personal greeting, such as &quot;Dear Mr &amp; Mrs O'Brien&quot; or &quot;Dear Sue and John&quot;</p>
<p>Optional parameters may be specided in a hash as follows:</p>

<pre>    salutation:
    The greeting word such as 'Dear' or 'Greetings'. If not spefied than 'Dear' is used
    sal_default:
    The default word used when a personalised salution cannot be generated. If not
    specified, than 'Friend' is used.
    sal_type:
    Can be either 'given_name' such as 'Dear Sue' or 'title_plus_name' such as 'Dear Ms Smith'
    If not specified, than 'given_name' is used.
</pre>
<p>If an error is detected during parsing, such as with the name &quot;AB Smith &amp; Associates&quot;, then the value of sal_default is used instead of a given name, or a title and surname. If the input string contains a conjunction, an 's' is added to the value of sal_default.</p>
<p>If the name contains a precursor, a default salutation is produced.</p> <h3>clean</h3>
<pre>   $good_name = clean(&quot;Bad Na9me&quot;);
</pre>
<p>&quot;clean&quot; is a stand alone function that does not require a name object. The input is a text string and the output is the string with:</p>

<pre>   all repeating spaces removed
   all characters not in the set (A-Z a-z - ' , . &amp;) removed
</pre> <h3>properties</h3>
<p>The &quot;properties&quot; method returns all the properties of the name, non_matching, number and type, as a hash.</p>
<dl> 
<dt>type</dt> 
<dd>The type of format a name is in, as one of the following strings:  <pre>    Mr_A_Smith_&amp;Ms_B_Jones
    Mr_&amp;Ms_A_&amp;B_Smith
    Mr_A_&amp;Ms_B_Smith
    Mr_&amp;Ms_A_Smith
    Mr_A_&amp;B_Smith
    Mr_John_Adam_Smith
    Mr_John_A_Smith
    Mr_John_Smith
    Mr_A_Smith
    John_Adam_Smith
    John_A_Smith
    J_Adam_Smith
    John_Smith
    A_Smith
    John
    unknown
    </pre> </dd> 
<dt>non_matching</dt> 
<dd>Returns any unmatched section that was found.</dd>
</dl> <h3>report</h3>
<p>Create a formatted text report to standard output listing - the input string, - the name and value of each defined component - any non matching component</p> <h2>LIMITATIONS</h2>
<p>The huge number of character combinations that can form a valid names makes it is impossible to correctly identify them all. Firstly, there are many ambiguities, which have no right answer.</p>

<pre>   Macbeth or MacBeth, are both valid spellings
   Is ED WOOD E.D. Wood or Edward Wood
   Is 'Mr Rapid Print' a name or a company
   Does  John Bradfield Smith have a middle name of Bradfield, or a surname of Bradfield-Smith?
</pre>
<p>One approach is to have large lookup files of names and words, statistical rules and fuzzy logic to attempt to derive context. This approach gives high levels of accuracy but uses a lot of your computers time and resources.</p>
<p>NameParse takes the approach of using a limited set of rules, based on the formats that are commonly used by business to represent peoples names. This gives us fairly high accuracy, with acceptable speed and program size.</p>
<p>NameParse will accept names from many countries, like Van Der Heiden, De La Mare and Le Fontain. Having said that, it is still biased toward English, because the precursors, titles and conjunctions are based on English usage.</p>
<p>Names with two or more words, but no separating hyphen are not recognized. This is a real quandary as Indian, Chinese and other names can have several components. If these are allowed for, any component after the surname will also be picked up. For example in &quot;Mr AB Jones Trading As Jones Pty Ltd&quot; will return a surname of &quot;Jones Trading&quot;.</p>
<p>Because of the large combination of possible names defined in the grammar, the program is not very fast, except for the more limited &quot;case_surname&quot; subroutine. See the &quot;Future Directions&quot; section for possible speed ups.</p>
<p>As the parser has a very limited understanding of context, the &quot;John_Adam_Smith&quot; name type is most likely to cause problems, as it contains no known tokens like a title. A string such as &quot;National Australia Bank&quot; would be accepted as a valid name, first name National etc. Supplying a list of common pronouns as exceptions could solve this problem.</p> <h2>REFERENCES</h2>
<p>&quot;The Wordsworth Dictionary of Abbreviations &amp; Acronyms&quot; (1997)</p>
<p>Australian Standard AS4212-1994 &quot;Geographic Information Systems - Data Dictionary for transfer of street addressing information&quot;</p> <h2>FUTURE DIRECTIONS</h2>
<p>Define grammar for other languages. Hopefully, all that would be needed is to specify a new module with its own grammar, and inherit all the existing methods. I don't have the knowledge of the naming conventions for non-english languages.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/kimryan/Lingua-EN-NameParse&gt;</p> <h2>SEE ALSO</h2>
<p>Lingua::EN::AddressParse, Lingua::EN::MatchNames, Lingua::EN::NickNames, Lingua::EN::NameCase, Parse::RecDescent</p> <h2>BUGS</h2>
<p>Names with accented characters (acute, circumfelx etc) will not be parsed correctly. A work around is to replace the character class [a-z] with \w in the appropriate rules in the grammar tree, but this could lower the accuracy of names based purely on ASCII text.</p> <h2>CREDITS</h2>
<p>Thanks to all the people who provided ideas and suggestions, including -</p>

<pre>   Damian Conway,  author of Parse::RecDescent
   Mark Summerfield author of Lingua::EN::NameCase,
   Ron Savage, Alastair Adam Huffman, Douglas Wilson
   Peter Schendzielorz
</pre> <h2>AUTHOR</h2>
<p>NameParse was written by Kim Ryan &lt;kimryan at cpan dot org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2018 Kim Ryan. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>case_all_reversed</h2>
<p>Apply correct capitalisation to a person's entire name and reverse the order so that surname is first, followed by the other components, such as: Smith, Mr John A Useful for creating a list of names that can be sorted by surname.</p>
<p>If name type is unknown , returns null</p>
<p>If the name type has a joint name, such as 'Mr_A_Smith_Ms_B_Jones', return null, as it is ambiguous which surname to place at the start of the string</p>
<p>Else, returns a string of all cased components in correct reversed order</p>
