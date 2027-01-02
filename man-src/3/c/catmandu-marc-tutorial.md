---
title: "Catmandu::MARC::Tutorial(3)"
name: "catmandu-marc-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-marc-tutorial/"
description: "Catmandu::MARC::Tutorial – A documentation-only module for new users of Catmandu::MARC"
---

<p>Catmandu::MARC::Tutorial – A documentation-only module for new users of Catmandu::MARC</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc Catmandu::MARC::Tutorial</code></pre><h2>UTF-8</h2> <h3>MARC8 and UTF-8</h3>
<p>The current Catmandu MARC tools are targetted for processing UTF-8 encoded files. When you have MARC8 encoded data tools like MarcEdit &lt;https://marcedit.reeset.net/&gt; or &quot;yaz-marcdump&quot; &lt;https://software.indexdata.com/yaz/doc/yaz-marcdump.html&gt; can be used to create a UTF-8 encoded file:</p>

<pre>   $ yaz-marcdump -f MARC-8 -t UTF-8 -o marc -l 9=97 marc21.raw &gt; marc21.utf8.raw
</pre> <h3>Unicode errors</h3>
<p>If you process UTF-8 encoded files which contain faulty characters, you will get a fatal error message like:</p>

<pre>  utf8 &quot;\xD8&quot; does not map to Unicode at ...
</pre>
<p>Use the iconv (libc6-dev Linux package) tool, to preprocess the data and discard faulty characters:</p>

<pre>  $ iconv -c -f UTF-8 -t UTF-8 marc21.utf8.raw | catmandu convert MARC --type RAW to JSON
</pre> <h3>Convert a decomposed UTF-8 file to a combined UTF-8 file and vice versa</h3>
<p>For example, the character ä can be represented as</p>
<p>&quot;ä&quot;, that is the codepoint U+00E4 (two bytes c3 a4 in UTF-8 encoding), or as &quot;ä&quot;, that is the two codepoints U+0061 U+0308 (three bytes 61 cc 88 in UTF-8).</p>
<p>The uconv tool (from the libicu-dev Linux package) can be used to convert these types of files:</p>

<pre>    $ uconv -x any-nfc &lt; decomposed.txt &gt; combined.txt
    $ uconv -x any-nfd &lt; combined.txt &gt; decomposed.txt
</pre> <h2>READING</h2> <h3>Convert MARC21 records into JSON</h3>
<p>The command below converts file data.mrc into JSON:</p>

<pre>   $ catmandu convert MARC to JSON &lt; data.mrc
</pre> <h3>Convert MARC21 records into MARC-XML</h3>
<pre>   $ catmandu convert MARC to MARC --type XML &lt; data.mrc
</pre> <h3>Convert UNIMARC records into JSON, XML, ...</h3>
<p>To read UNIMARC records use the RAW parser to get the correct character encoding.</p>

<pre>   $ catmandu convert MARC --type RAW to JSON &lt; data.mrc
   $ catmandu convert MARC --type RAW to MARC --type XML &lt; data.mrc
</pre> <h3>Create a CSV file containing all the titles</h3>
<p>To extract data from a MARC record on needs a Fix routine. This is a small language to manipulate data. In the example below we extract all 245 fields from MARC:</p>

<pre>   $ catmandu convert MARC to CSV --fix 'marc_map(245,title); retain(title)' &lt; data.mrc
</pre>
<p>The Fix &quot;marc_map&quot; puts the MARC 245 field in the &quot;title&quot; field. The Fix &quot;retain&quot; makes sure only the title field ends up in the CSV file.</p> <h3>Create a CSV file containing only the 245$a and 245$c subfields</h3>
<p>The &quot;marc_map&quot; Fix can get one or more subfields to extract from MARC:</p>

<pre>   $ catmandu convert MARC to CSV --fix 'marc_map(245ac,title); retain(title)' &lt; data.mrc
</pre> <h3>Create a CSV file which contains a repeated field</h3>
<p>In the example below the 650a field can be repeated in some MARC records. We will join all the repetitions in a comma delimited list for each record.</p>

<pre>   $ catmandu convert MARC to CSV --fix 'marc_map(650a,subject,join:&quot;,&quot;); retain(subject)' &lt; data.mrc
</pre> <h3>Create a list of all ISBN numbers in the data</h3>
<p>In the previous example we saw how all subjects can be printed using a few Fix commands. When a subject is repeated in a record, it will be written on one line joined by a comma:</p>

<pre>    subject1
    subject2,subject3
    subject4
</pre>
<p>In this example, record 1 contained 'subject1', record 2 'subject2' and 'subject3' and record 3 'subject4'. What should we use when we want a list of all values in a single long list?</p>
<p>In the example below we'll print all ISBN numbers in a batch of MARC records in one long list using the Text exporter:</p>

<pre>  $ catmandu convert MARC to Text --field_sep &quot;\n&quot; --fix 'marc_map(020a,isbn.$append); retain(isbn)' &lt; data.mrc
</pre>
<p>The first new thing is $append in the marc_map. This will create in &quot;isbn&quot; a list of all ISBN numbers found in the &quot;020a&quot; field. The &quot;Text&quot; exporter with the &quot;field_sep&quot; option will use all list values in the &quot;isbn&quot; field and writ them using new line as separator.</p> <h3>Create a list of all unique ISBN numbers in the data</h3>
<p>Given the result of the previous command, it is now easy to create a unique list of ISBN numbers with the UNIX &quot;uniq&quot; command:</p>

<pre> $ catmandu convert MARC to Text --field_sep &quot;\n&quot; --fix 'marc_map(020a,isbn.$append); retain(isbn)' &lt; data.mrc | sort | uniq
</pre> <h3>Create a list of the number of subjects per record</h3>
<p>We will create a list of subjects (650a) and count the number of items in this list for each record. The CSV file will contain the &quot;_id&quot; (record identifier) and &quot;subject&quot; the number of 650a fields.</p>
<p>Writing all Fixes on the command line can become tedious. In Catmandu it is possible to create a Fix script that contains all the Fix commands.</p>
<p>Open a text editor and create the &quot;myfix.fix&quot; file with content:</p>

<pre>    marc_map(650a,subject.$append)
    count(subject)
    retain(_id, subject)
</pre>
<p>And execute the command:</p>

<pre>   $ catmandu convert MARC to CSV --fix myfix.fix &lt; data.mrc
</pre> <h3>Create a list of all ISBN numbers for records with type 920a == book</h3>
<p>In the example we need an extra condition for match the content of the 920a field against the string &quot;book&quot;.</p>
<p>Open a text editor and create the &quot;myfix.fix&quot; file with content:</p>

<pre>    marc_map(020a,isbn.$append)
    marc_map(920a,type)
    select all_match(type,&quot;book&quot;) # select only the books
    select exists(isbn)           # select only the records with ISBN numbers
    retain(isbn)                  # only keep this field
</pre>
<p>Text after the &quot;#&quot; sign are inline code comments.</p>
<p>And run the command:</p>

<pre>    $ catmandu convert MARC to Text --field_sep &quot;\n&quot; --fix myfix.fix &lt; data.mrc
</pre> <h3>Show which MARC records don't contain a 900a field matching some list of values</h3>
<p>First we need to create a list of keys that need to be matched against our MARC records. In the example below we create a CSV file with a &quot;key&quot; , &quot;value&quot; header and all the keys that are OK:</p>

<pre>    $ cat mylist.txt
    key,value
    book,OK
    article,OK
    journal,OK
</pre>
<p>Next we create a Fix script that maps the MARC 900a field to a field called &quot;type&quot;. This &quot;type&quot; field we lookup in the &quot;mylist.txt&quot; file. If a match is found, then the &quot;type&quot; field will contain the value in the list (OK). When no match is found then the &quot;type&quot; will contain the original value. We reject all records that have OK as &quot;type&quot; and keep only the ones that weren't matched in the file.</p>
<p>Open a text editor and create the &quot;myfix.fix&quot; file with content:</p>

<pre>    marc_map(900a,type)
    lookup(type,'/tmp/mylist.txt')
    reject all_match(type,OK)
    retain(_id,type)
</pre>
<p>And now run the command:</p>

<pre>    $ catmandu convert MARC to CSV --fix myfix.fix &lt; data.mrc
</pre> <h2>Create a CSV file of all ISSN numbers found at any MARC field</h2>
<p>To process this information we need to create a Fix script like the one below (line numbers are added here to explain the working of this script but should not be included in the script):</p>

<pre>    01: marc_map('***',text.$append)
    02:
    03: filter(text,'(\b\d{4}-?\d{3}[\dxX]\b)')
    04: replace_all(text.*,'.*(\b\d{4}-?\d{3}[\dxX]\b).*',$1)
    05:
    06: do list(path:text)
    07:   unless is_valid_issn(.)
    08:     reject()
    09:   end
    10: end
    11:
    12: vacuum()
    13:
    14: select exists(text)
    15:
    16: join_field(text,' ; ')
    17:
    18: retain(_id,text)
</pre>
<p>On line 01 all the text in the MARC record is mapped into a &quot;text&quot; array. On line 03 we filter out this array all the lines that contain an ISSN string using a regular expression. On line 04 the &quot;replace_all&quot; is used to delete everything in the &quot;text&quot; array that isn't an ISSN number. On line 06-10 we go over every ISSN string and check if it has a valid checksum and erase it when not. On line 12 we use the &quot;vacuum&quot; function to remove any remaining empty fields On line 14 we select only the records that contain a valid ISSN number On line 16 the ISSN get joined by a semicolon ';' into a long string On line 18 we keep only the record id and the ISSNs in for the report.</p>
<p>Run this Fix script (without the line number) using this command</p>

<pre>    $ catmandu convert MARC to CSV --fix myfix.fix &lt; data.mrc
</pre> <h3>Create a MARC validator</h3>
<p>For this example we need a Fix script that contains validation rules we need to check. For instance, we require to have a 245 field and at least a 008 control field with a date filled in. This can be coded as in:</p>

<pre>    # Check if a 245 field is present
    unless marc_has('245')
      log(&quot;no 245 field&quot;,level:ERROR)
    end
    # Check if there is more than one 245 field
    if marc_has_many('245')
      log(&quot;more than one 245 field?&quot;,level:ERROR)
    end
    # Check if in 008 position 7 to 10 contains a 4 digit number ('\d' means digit)
    unless marc_match('008/07-10','\d{4}')
      log(&quot;no 4-digit year in 008 position 7 -&gt; 10&quot;,level:ERROR)
    end
</pre>
<p>Put this Fix script in a file &quot;myfix.fix&quot; and execute the Catmandu command with the &quot;-D&quot; option for logging and the Null exporter to discard the normal output</p>

<pre>    $ catmandu -D convert MARC to Null --fix myfix.fix &lt; data.mrc
</pre> <h2>TRANSFORMING</h2> <h3>Add a new MARC field</h3>
<p>In the example bellow we add new 856 field to the record with a $u subfield containing the Google homepage:</p>

<pre>   marc_add(856,u,&quot;http://www.google.com&quot;)
</pre>
<p>A control field can be added by using the '_' subfield</p>

<pre>   marc_add(009,_,0123456789)
</pre>
<p>Maybe you want to copy the data from one subfield to another. Use the marc_map to store the data first in a temporary field and add it later to the new field:</p>

<pre>   # copy a subfield
   marc_map(001,tmp)
   # maybe process the data a bit
   append(tmp,&quot;-mytest&quot;)
   # add the contents of the tmp field to the new 009 field
   marc_add(009,_,$.tmp)
</pre> <h3>Set a MARC subfield</h3>
<p>Set the $h subfield to a new value (or create it when it doesn't exist yet):</p>

<pre>   marc_set(100h, test123)
</pre>
<p>Only set the 100 field if the first indicator is 3</p>

<pre>   marc_set(100[3]h, test123)
</pre> <h3>Remove a MARC (sub)field</h3>
<p>Remove all fields 500 , 501 , 5** :</p>

<pre>   marc_remove(5**)
</pre>
<p>Remove all 245h fields:</p>

<pre>   marc_remove(245h)
</pre> <h3>Append text to a MARC field</h3>
<p>Append a period to the 500 field is there isn't already there:</p>

<pre>  do marc_each()
    unless marc_match(500, &quot;\.$&quot;)    # Only if the current field 500 doesn't end with a period
      marc_append(500,&quot;.&quot;)           # Add to the current 500 field a period
    end
  end
</pre>
<p>Use the Catmandu::Fix::Bind::marc_each Bind to loop over all MARC fields. In the context of the &quot;do -- end&quot; only one MARC field at a time is visible for the &quot;marc_*&quot; fixes.</p> <h3>The marc_each binder</h3>
<p>All &quot;marc_*&quot; fixes will operate on all MARC fields matching a MARC path. For example,</p>

<pre>   marc_remove(856)
</pre>
<p>will remove all 856 MARC fields. In some cases you may want to change only some of the fields in a record. You could write:</p>

<pre>  if marc_match(856u,&quot;google&quot;)
     marc_remove(856)
  end
</pre>
<p>in the hope it would remove the 856 fields that contain the text &quot;google&quot; in the $u subfield. Alas, this is not what will happen. The &quot;if&quot; condition will match when the record contains one or more 856u fields containing &quot;google&quot;. The &quot;marc_remove&quot; Fix will delete <b>all</b> 856 fields. To correctly remove only the 856 fields in the context of the &quot;if&quot; statement the &quot;marc_each&quot; binder is required:</p>

<pre>  do marc_each()
    if marc_match(856u,&quot;google&quot;)
       marc_remove(856)
    end
  end
</pre>
<p>The &quot;marc_each&quot; will loop over all MARC fields one at a time. The if statement will only match when the current MARC field is 856 and the $u field contains &quot;google&quot;. The marc_remove(856) will only delete the current 856 field.</p>
<p>In &quot;marc_each&quot; binder, it seems for all Fixes as if there is only one field at a time visible in the record. This Fix will not work:</p>

<pre>  do marc_each()
    if marc_match(856u,&quot;google&quot;)
       marc_remove(900)           # &lt;-- there is only a 856 field in the current context
    end
  end
</pre> <h3>marc_copy, marc_cut and marc_paste</h3>
<p>The Catmandu::Fix::marc_copy, Catmandu::Fix::marc_cut, Catmandu::Fix::marc_paste Fixes are needed when complicated edits are needed in MARC record.</p>
<p>The &quot;marc_copy&quot; fill copy parts of a MARC record matching a MARC_PATH to a temporary variable. This tempoarary variable will contain an ARRAY of HASHes containing the content of the MARC field.</p>
<p>For instance,</p>

<pre>  marc_copy(650, tmp)
</pre>
<p>The &quot;tmp&quot; will contain something like:</p>

<pre>  tmp:[
      {
          &quot;subfields&quot; : [
              {
                  &quot;a&quot; : &quot;Perl (Computer program language)&quot;
              }
          ],
          &quot;ind1&quot; : &quot; &quot;,
          &quot;ind2&quot; : &quot;0&quot;,
          &quot;tag&quot; : &quot;650&quot;
    },
    {
          &quot;ind1&quot; : &quot; &quot;,
          &quot;subfields&quot; : [
              {
                  &quot;a&quot; : &quot;Web servers.&quot;
              }
          ],
          &quot;tag&quot; : &quot;650&quot;,
          &quot;ind2&quot; : &quot;0&quot;
    }
  ]
</pre>
<p>This structure can be edited with all the Catmandu fixes. For instance you can set the first indicator to '1':</p>

<pre>  set_field(tmp.*.ind1 , 1)
</pre>
<p>The JSON path &quot;tmp.*.ind1&quot; will match all the first indicators. The JSON path &quot;tmp.*.tag&quot; will match all the MARC tags. The JSON path &quot;tmp.*.subfields.*.a&quot; will match all the $a subfields. For instance, to change all 'Perl' into 'Python' in the $a subfield use this Fix:</p>

<pre>  replace_all(tmp.*.subfields.*.a,&quot;Perl&quot;,&quot;Python&quot;)
</pre>
<p>When the fields need to be places back into the record the &quot;marc_paste&quot; command can be used:</p>

<pre>   marc_paste(subjects)
</pre>
<p>This will add all 650 fields in the &quot;tmp&quot; temporary variable at the <b>end</b> of the record. You can change the MARC fields in place using the &quot;march_each&quot; binder:</p>

<pre>  do marc_each()
     # Select only the 650 fields
     if marc_has(650)
        # Create a working copy
        marc_copy(650,tmp)
        # Change some fields
        set_field(tmp.*.ind1 , 1)
        # Paste the result back
        marc_paste(tmp)
     end
  end
</pre>
<p>The &quot;marc_cut&quot; Fix works like &quot;marc_copy&quot; but will delete the matching MARC field from the record.</p> <h3>Rename MARC subfields</h3>
<p>In the example below we rename each $1 subfield in the MARC record to $0 using the Catmandu::Fix::marc_cut, Catmandu::Fix::marc_paste and Catmandu::Fix::rename fixes:</p>

<pre>    # For each marc field...
    do marc_each()
       # Cut the field into tmp..
       marc_cut(***,tmp)
       # Rename every 1 subfield to 0
       rename(tmp.*.subfields.*,1,0)
       # And paste it back
       marc_paste(tmp)
    end
</pre>
<p>The &quot;marc_each&quot; bind will loop over all the MARC fields. With &quot;marc_cut&quot; we store any field (&quot;***&quot; matches every field) into a &quot;tmp&quot; field. The &quot;marc_cut&quot; creates an array structure in &quot;tmp&quot; which is easy to process using the Fix language. Using the &quot;rename&quot; function we search for all the subfields, and replace the field matching the regular expression 1 with 0. At the end, we paste back the &quot;tmp&quot; field into the record.</p> <h3>Setting and remove MARC indicators</h3>
<p>In the example below we set every indicator1 of the 500 field to the value &quot;0&quot;. We will use the Catmandu::Fix::Bind::marc_each bind with a loop variable:</p>

<pre>    # For each marc field...
    do marc_each(var:this)
       # If the marc field is a 500 field
       if marc_has(500)
          # Set the indicator1 to value &quot;0&quot;
          set_field(this.ind1,0)
          # Store the result back into the MARC record
          marc_remove(500)
          marc_paste(this)
       end
     end
</pre>
<p>Using the same method indicators can also be deleted by setting their value to a space &quot; &quot;.</p> <h3>Adding a new MARC subfield</h3>
<p>In the example below we append a new MARC subfield $z to the 500 field with value test. We will use the Catmandu::Fix::Bind::marc_each bind with a loop variable:</p>

<pre>    # For each marc field...
    do marc_each(var:this)
       # If the marc field is a 500 field
       if marc_has(500)
          # add a new subfield z
          add_field(this.subfields.$append.z,Test)
          # Store the result back into the MARC record
          marc_remove(500)
          marc_paste(this)
       end
    end
</pre> <h3>Remove all non-numeric fields from the MARC record</h3>
<pre>    # For each marc field...
    do marc_each(var:this)
       # If we have a non-numeric fields
       unless all_match(this.tag,&quot;\d{3}&quot;)
          # Remove this tag
          marc_remove(***)
       end
    end
</pre> <h2>WRITING</h2> <h3>Convert a MARC record into a MARC record (do nothing)</h3>
<pre>    $ catmandu convert MARC to MARC &lt; data.mrc &gt; output.mrc
</pre> <h3>Add a 920a field with value 'checked' to all records</h3>
<pre>    $ catmandu convert MARC to MARC --fix 'marc_add(&quot;900&quot;,a,&quot;checked&quot;)' &lt; data.mrc &gt; output.mrc
</pre> <h3>Delete the 024 fields from all MARC records</h3>
<pre>    $ catmandu convert MARC to MARC --fix 'marc_remove(&quot;024&quot;)' &lt; data.mrc &gt; output.mrc
</pre> <h3>Set the 650p field to 'test' for all records</h3>
<pre>    $ catmandu convert MARC to MARC --fix 'marc_add(&quot;650p&quot;,&quot;test&quot;)' &lt; data.mrc &gt; output.mrc
</pre> <h3>Select only the records with 900a == book</h3>
<pre>    $ catmandu convert MARC to MARC --fix 'marc_map(900a,type); select all_match(type,book)' &lt; data.mrc &gt; output.mrc
</pre>
<p>The &quot;all_match&quot; also allows a regular expressions:</p>

<pre>    $ catmandu convert MARC to MARC --fix 'marc_map(900a,type); select all_match(type,&quot;[Bb]ook&quot;)' &lt; data.mrc &gt; output.mrc
</pre> <h3>Select only the records with 900a values in a given CSV file</h3>
<p>Create a CSV file with name,value pairs (need two columns):</p>

<pre>    $ cat values.csv
    name,values
    book,1
    journal,1
    movie,1
    $ catmandu convert MARC to MARC --fix myfixes.txt &lt; data.mrc &gt; output.mrc
    with myfixes.txt like:
    do marc_each()
       marc_map(900a,test)
       lookup(test,values.csv,default:0)
       select all_match(test,1)
       remove_field(test)
    end
</pre>
<p>We use a &quot;do <b>marc_each()</b> ... end&quot; loop because 900a fields can be repeated. If a MARC tag isn't repeatable this loop not isn't needed. With marc_map we copy first the value of a marc subfield to a 'test' field. This test we lookup against the CSV file. Then, we select only the records that are found in the CSV file (and return the correct value).</p> <h2>DEDUPLICATION</h2> <h3>Check for duplicate ISBN numbers in a MARC file</h3>
<p>In this example we extract from a MARC file all the ISBN numbers from the 020 and do a little bit of data cleaning using the Catmandu::Identifier project. To install this package, we run this command:</p>

<pre>    $ cpanm Catmandu::Identifier
</pre>
<p>To extract all the ISBN numbers we use this Fix script 'dedup.fix':</p>

<pre>    marc_map(020a, identifier.$append)
    replace_all(identifier.*,&quot;\s+.*&quot;,&quot;&quot;)
    do list(path:identifier)
      isbn13(.)
    end
    do hashmap(exporter:YAML)
      copy_field(identifier,key)
      copy_field(_id,value)
    end
</pre>
<p>The first &quot;marc_map&quot; fix maps every 020 field to an identifier array. The &quot;replace_all&quot; cleans the data a bit and deletes some unwanted text. The &quot;do list&quot; will transform all the ISBN numbers to ISBN13. The &quot;do hashmap&quot; will create an internal mapping table of identifier,_id key value pairs. For very identifier, one or more _id can be stored. At the end of all MARC processing this mapping table is dumped from memory as a YAML document.</p>
<p>Run this fix as:</p>

<pre>    $ catmandu convert MARC to Null --fix dedup.fix &lt; marc.mrc &gt; output.yml
</pre>
<p>The output YAML file will contain the ISBN to document ID mapping. We only need the ISBN numbers with more than one hit. We need a little bit of cleanup on this YAML file to reach our final result. Use the following 'cleanup.fix' script:</p>

<pre>    select exists(value.1)
    join_field(value,&quot;,&quot;)
</pre>
<p>This first &quot;select&quot; fix selects only the records with more than one hit. The &quot;join_field&quot; will turn the array of results into a string. Execute this Fix like:</p>

<pre>    $ catmandu convert YAML to TSV --fix cleanup.fix &lt; output.yml &gt; result.csv
</pre>
<p>This will provide a tab delimited file of double isbn numbers in the MARC input file.</p>
