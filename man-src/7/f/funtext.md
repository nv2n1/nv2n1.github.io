---
title: "funtext(7)"
name: "funtext"
section: "7"
letter: "f"
url: "/docs/linux/man/7-funtext/"
description: "Funtext – Support for Column-based Text Files"
---

<p>Funtext – Support for Column-based Text Files</p> <h2>SYNOPSIS</h2>
<pre><code>This document contains a summary of the options for processing column-based text files.</code></pre><h2>DESCRIPTION</h2>
<p>Funtools will automatically sense and process &quot;standard&quot; column-based text files as if they were FITS binary tables without any change in Funtools syntax. In particular, you can filter text files using the same syntax as FITS binary tables:</p>

<pre>  fundisp foo.txt'[cir 512 512 .1]'
  fundisp -T foo.txt &gt; foo.rdb
  funtable foo.txt'[pha=1:10,cir 512 512 10]' foo.fits
</pre>
<p>The first example displays a filtered selection of a text file. The second example converts a text file to an RDB file. The third example converts a filtered selection of a text file to a FITS binary table.</p>
<p>Text files can also be used in Funtools image programs. In this case, you must provide binning parameters (as with raw event files), using the bincols keyword specifier:</p>

<pre>  bincols=([xname[:tlmin[:tlmax:[binsiz]]]],[yname[:tlmin[:tlmax[:binsiz]]]
</pre>
<p>For example:</p>

<pre>  funcnts foo'[bincols=(x:1024,y:1024)]' &quot;ann 512 512 0 10 n=10&quot;
</pre>
<p><b>Standard Text Files</b></p>
<p>Standard text files have the following characteristics:</p>
<ul> <li>Optional comment lines start with #</li> <li>Optional blank lines are considered comments</li> <li>An optional table header consists of the following (in order):</li>
</ul> <ul> <li>a single line of alpha-numeric column names</li> <li>an optional line of unit strings containing the same number of cols</li> <li>an optional line of dashes containing the same number of cols</li>
</ul> 
<ul> <li>Data lines follow the optional header and (for the present) consist of <br/> the same number of columns as the header.</li> <li>Standard delimiters such as space, tab, comma, semi-colon, and bar.</li>
</ul>
<p>Examples:</p>

<pre>  # rdb file
  foo1  foo2    foo3    foos
  ----  ----    ----    ----
  1     2.2     3       xxxx
  10    20.2    30      yyyy
</pre>

<pre>  # multiple consecutive whitespace and dashes
  foo1   foo2    foo3 foos
  ---    ----    ---- ----
     1    2.2    3    xxxx
    10   20.2    30   yyyy
</pre>

<pre>  # comma delims and blank lines
  foo1,foo2,foo3,foos
</pre>

<pre>  1,2.2,3,xxxx
  10,20.2,30,yyyy
</pre>

<pre>  # bar delims with null values
  foo1⎪foo2⎪foo3⎪foos
  1⎪⎪3⎪xxxx
  10⎪20.2⎪⎪yyyy
</pre>

<pre>  # header-less data
  1     2.2   3 xxxx
  10    20.2 30 yyyy
</pre>
<p>The default set of token delimiters consists of spaces, tabs, commas, semi-colons, and vertical bars. Several parsers are used simultaneously to analyze a line of text in different ways. One way of analyzing a line is to allow a combination of spaces, tabs, and commas to be squashed into a single delimiter (no null values between consecutive delimiters). Another way is to allow tab, semi-colon, and vertical bar delimiters to support null values, i.e. two consecutive delimiters implies a null value (e.g. RDB file). A successful parser is one which returns a consistent number of columns for all rows, with each column having a consistent data type. More than one parser can be successful. For now, it is assumed that successful parsers all return the same tokens for a given line. (Theoretically, there are pathological cases, which will be taken care of as needed). Bad parsers are discarded on the fly.</p>
<p>If the header does not exist, then names &quot;col1&quot;, &quot;col2&quot;, etc. are assigned to the columns to allow filtering. Furthermore, data types for each column are determined by the data types found in the columns of the first data line, and can be one of the following: string, int, and double. Thus, all of the above examples return the following display:</p>

<pre>  fundisp foo'[foo1&gt;5]'
        FOO1                  FOO2       FOO3         FOOS
  ---------- --------------------- ---------- ------------
          10           20.20000000         30         yyyy
</pre>
<p><b>Comments Convert to Header Params</b></p>
<p>Comments which precede data rows are converted into header parameters and will be written out as such using funimage or funhead. Two styles of comments are recognized:</p>
<p>1. FITS-style comments have an equal sign &quot;=&quot; between the keyword and value and an optional slash &quot;/&quot; to signify a comment. The strict FITS rules on column positions are not enforced. In addition, strings only need to be quoted if they contain whitespace. For example, the following are valid FITS-style comments:</p>

<pre>  # fits0 = 100
  # fits1 = /usr/local/bin
  # fits2 = &quot;/usr/local/bin /opt/local/bin&quot;
  # fits3c = /usr/local/bin /opt/local/bin /usr/bin
  # fits4c = &quot;/usr/local/bin /opt/local/bin&quot; / path dir
</pre>
<p>Note that the fits3c comment is not quoted and therefore its value is the single token &quot;/usr/local/bin&quot; and the comment is &quot;opt/local/bin /usr/bin&quot;. This is different from the quoted comment in fits4c.</p>
<p>2. Free-form comments can have an optional colon separator between the keyword and value. In the absence of quote, all tokens after the keyword are part of the value, i.e. no comment is allowed. If a string is quoted, then slash &quot;/&quot; after the string will signify a comment. For example:</p>

<pre>  # com1 /usr/local/bin
  # com2 &quot;/usr/local/bin /opt/local/bin&quot;
  # com3 /usr/local/bin /opt/local/bin /usr/bin
  # com4c &quot;/usr/local/bin /opt/local/bin&quot; / path dir
</pre>

<pre>  # com11: /usr/local/bin
  # com12: &quot;/usr/local/bin /opt/local/bin&quot;
  # com13: /usr/local/bin /opt/local/bin /usr/bin
  # com14c: &quot;/usr/local/bin /opt/local/bin&quot; / path dir
</pre>
<p>Note that com3 and com13 are not quoted, so the whole string is part of the value, while comz4c and com14c are quoted and have comments following the values.</p>
<p>Some text files have column name and data type information in the header. You can specify the format of column information contained in the header using the &quot;hcolfmt=&quot; specification. See below for a detailed description.</p>
<p><b>Multiple Tables in a Single File</b></p>
<p>Multiple tables are supported in a single file. If an RDB-style file is sensed, then a ^L (vertical tab) will signify end of table. Otherwise, an end of table is sensed when a new header (i.e., all alphanumeric columns) is found. (Note that this heuristic does not work for single column tables where the column type is ASCII and the table that follows also has only one column.) You also can specify characters that signal an end of table condition using the <b>eot=</b> keyword. See below for details.</p>
<p>You can access the nth table (starting from 1) in a multi-table file by enclosing the table number in brackets, as with a FITS extension:</p>

<pre>  fundisp foo'[2]'
</pre>
<p>The above example will display the second table in the file. (Index values start at 1 in oder to maintain logical compatibility with FITS files, where extension numbers also start at 1).</p>
<p><b></b><b><i>TEXT()</i></b><b> Specifier</b></p>
<p>As with <i>ARRAY()</i> and <i>EVENTS()</i> specifiers for raw image arrays and raw event lists respectively, you can use <i>TEXT()</i> on text files to pass key=value options to the parsers. An empty set of keywords is equivalent to not having <i>TEXT()</i> at all, that is:</p>

<pre>  fundisp foo
  fundisp foo'[TEXT()]'
</pre>
<p>are equivalent. A multi-table index number is placed before the <i>TEXT()</i> specifier as the first token, when indexing into a multi-table:</p>

<pre>  fundisp foo'[2,TEXT(...)]'
</pre>
<p>The filter specification is placed after the <i>TEXT()</i> specifier, separated by a comma, or in an entirely separate bracket:</p>

<pre>  fundisp foo'[TEXT(...),circle 512 512 .1]'
  fundisp foo'[2,TEXT(...)][circle 512 512 .1]'
</pre>
<p><b></b><b><i>Text()</i></b><b> Keyword Options</b></p>
<p>The following is a list of keywords that can be used within the <i>TEXT()</i> specifier (the first three are the most important):</p>
<ul> <li>delims=&quot;[delims]&quot; <p>Specify token delimiters for this file. Only a single parser having these delimiters will be used to process the file.</p>  <pre>  fundisp foo.fits'[TEXT(delims=&quot;!&quot;)]'
  fundisp foo.fits'[TEXT(delims=&quot;\t%&quot;)]'
    </pre> </li> <li>comchars=&quot;[comchars]&quot; <p>Specify comment characters. You must include &quot;\n&quot; to allow blank lines. These comment characters will be used for all standard parsers (unless delims are also specified).</p>  <pre>  fundisp foo.fits'[TEXT(comchars=&quot;!\n&quot;)]'
    </pre> </li> <li>cols=&quot;[name1:type1 ...]&quot; <p>Specify names and data type of columns. This overrides header names and/or data types in the first data row or default names and data types for header-less tables.</p>  <pre>  fundisp foo.fits'[TEXT(cols=&quot;x:I,y:I,pha:I,pi:I,time:D,dx:E,dy:e&quot;)]'
    </pre> <p>If the column specifier is the only keyword, then the cols= is not required (in analogy with <i>EVENTS()</i>):</p>  <pre>  fundisp foo.fits'[TEXT(x:I,y:I,pha:I,pi:I,time:D,dx:E,dy:e)]'
    </pre> <p>Of course, an index is allowed in this case:</p>  <pre>  fundisp foo.fits'[2,TEXT(x:I,y:I,pha:I,pi:I,time:D,dx:E,dy:e)]'
    </pre> </li> <li>eot=&quot;[eot delim]&quot; <p>Specify end of table string specifier for multi-table files. RDB files support ^L. The end of table specifier is a string and the whole string must be found alone on a line to signify EOT. For example:</p>  <pre>  fundisp foo.fits'[TEXT(eot=&quot;END&quot;)]'
    </pre> <p>will end the table when a line contains &quot;END&quot; is found. Multiple lines are supported, so that:</p>  <pre>  fundisp foo.fits'[TEXT(eot=&quot;END\nGAME&quot;)]'
    </pre> <p>will end the table when a line contains &quot;END&quot; followed by a line containing &quot;GAME&quot;.</p> <p>In the absence of an EOT delimiter, a new table will be sensed when a new header (all alphanumeric columns) is found.</p> </li> <li>null1=&quot;[datatype]&quot; <p>Specify data type of a single null value in row 1. Since column data types are determined by the first row, a null value in that row will result in an error and a request to specify names and data types using cols=. If you only have a one null in row 1, you don't need to specify all names and columns. Instead, use null1=&quot;type&quot; to specify its data type.</p> </li> <li>alen=[n] <p>Specify size in bytes for ASCII type columns. FITS binary tables only support fixed length ASCII columns, so a size value must be specified. The default is 16 bytes.</p> </li> <li>nullvalues=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether to expect null values. Give the parsers a hint as to whether null values should be allowed. The default is to try to determine this from the data.</p> </li> <li>whitespace=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether surrounding white space should be kept as part of string tokens. By default surrounding white space is removed from tokens.</p> </li> <li>header=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether to require a header. This is needed by tables containing all string columns (and with no row containing dashes), in order to be able to tell whether the first row is a header or part of the data. The default is false, meaning that the first row will be data. If a row dashes are present, the previous row is considered the column name row.</p> </li> <li>units=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether to require a units line. Give the parsers a hint as to whether a row specifying units should be allowed. The default is to try to determine this from the data.</p> </li> <li>i2f=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether to allow int to float conversions. If a column in row 1 contains an integer value, the data type for that column will be set to int. If a subsequent row contains a float in that same column, an error will be signaled. This flag specifies that, instead of an error, the float should be silently truncated to int. Usually, you will want an error to be signaled, so that you can specify the data type using cols= (or by changing the value of the column in row 1).</p> </li> <li>comeot=[&quot;true&quot;⎪&quot;false&quot;⎪0⎪1⎪2] <p>Specify whether comment signifies end of table. If comeot is 0 or false, then comments do not signify end of table and can be interspersed with data rows. If the value is true or 1 (the default for standard parsers), then non-blank lines (e.g. lines beginning with '#') signify end of table but blanks are allowed between rows. If the value is 2, then all comments, including blank lines, signify end of table.</p> </li> <li>lazyeot=[&quot;true&quot;⎪&quot;false&quot;] <p>Specify whether &quot;lazy&quot; end of table should be permitted (default is true for standard formats, except rdb format where explicit ^L is required between tables). A lazy EOT can occur when a new table starts directly after an old one, with no special EOT delimiter. A check for this EOT condition is begun when a given row contains all string tokens. If, in addition, there is a mismatch between the number of tokens in the previous row and this row, or a mismatch between the number of string tokens in the prev row and this row, a new table is assumed to have been started. For example:</p>  <pre>  ival1 sval3
  ----- -----
  1     two
  3     four
    </pre>  <pre>  jval1 jval2 tval3
  ----- ----- ------
  10    20    thirty
  40    50    sixty
    </pre> <p>Here the line &quot;jval1 ...&quot; contains all string tokens. In addition, the number of tokens in this line (3) differs from the number of tokens in the previous line (2). Therefore a new table is assumed to have started. Similarly:</p>  <pre>  ival1 ival2 sval3
  ----- ----- -----
  1     2     three
  4     5     six
    </pre>  <pre>  jval1 jval2 tval3
  ----- ----- ------
  10    20    thirty
  40    50    sixty
    </pre> <p>Again, the line &quot;jval1 ...&quot; contains all string tokens. The number of string tokens in the previous row (1) differs from the number of tokens in the current <i>row</i>(3). We therefore assume a new table as been started. This lazy EOT test is not performed if lazyeot is explicitly set to false.</p> </li> <li>hcolfmt=[header column format] <p>Some text files have column name and data type information in the header. For example, VizieR catalogs have headers containing both column names and data types:</p>  <pre>  #Column e_Kmag  (F6.3)  ?(k_msigcom) K total magnitude uncertainty (4)  [ucd=ERROR]
  #Column Rflg    (A3)    (rd_flg) Source of JHK default mag (6)  [ucd=REFER_CODE]
  #Column Xflg    (I1)    [0,2] (gal_contam) Extended source contamination (10) [ucd=CODE_MISC]
    </pre> <p>while Sextractor files have headers containing column names alone:</p>  <pre>  #   1 X_IMAGE         Object position along x                         [pixel]
  #   2 Y_IMAGE         Object position along y                         [pixel]
  #   3 ALPHA_J2000     Right ascension of barycenter (J2000)           [deg]
  #   4 DELTA_J2000     Declination of barycenter (J2000)               [deg]
    </pre> <p>The hcolfmt specification allows you to describe which header lines contain column name and data type information. It consists of a string defining the format of the column line, using &quot;$col&quot; (or &quot;$name&quot;) to specify placement of the column name, &quot;$fmt&quot; to specify placement of the data format, and &quot;$skip&quot; to specify tokens to ignore. You also can specify tokens explicitly (or, for those users familiar with how sscanf works, you can specify scanf skip specifiers using &quot;%*&quot;). For example, the VizieR hcolfmt above might be specified in several ways:</p>  <pre>  Column $col ($fmt)    # explicit specification of &quot;Column&quot; string
  $skip  $col ($fmt)    # skip one token
  %*s $col  ($fmt)      # skip one string (using scanf format)
    </pre> <p>while the Sextractor format might be specified using:</p>  <pre>  $skip $col            # skip one token  
  %*d $col              # skip one int (using scanf format)
    </pre> <p>You must ensure that the hcolfmt statement only senses actual column definitions, with no false positives or negatives. For example, the first Sextractor specification, &quot;$skip $col&quot;, will consider any header line containing two tokens to be a column name specifier, while the second one, &quot;%*d $col&quot;, requires an integer to be the first token. In general, it is preferable to specify formats as explicitly as possible.</p> <p>Note that the VizieR-style header info is sensed automatically by the funtools standard VizieR-like parser, using the hcolfmt &quot;Column $col ($fmt)&quot;. There is no need for explicit use of hcolfmt in this case.</p> </li> <li>debug=[&quot;true&quot;⎪&quot;false&quot;] <p>Display debugging information during parsing.</p> </li>
</ul>
<p><b>Environment Variables</b></p>
<p>Environment variables are defined to allow many of these <i>TEXT()</i> values to be set without having to include them in <i>TEXT()</i> every time a file is processed:</p>

<pre>  keyword       environment variable
  -------       --------------------
  delims        TEXT_DELIMS
  comchars      TEXT_COMCHARS
  cols          TEXT_COLUMNS
  eot           TEXT_EOT
  null1         TEXT_NULL1
  alen          TEXT_ALEN
  bincols       TEXT_BINCOLS
  hcolfmt       TEXT_HCOLFMT
</pre>
<p><b>Restrictions and Problems</b></p>
<p>As with raw event files, the '+' (copy extensions) specifier is not supported for programs such as funtable.</p>
<p>String to int and int to string data conversions are allowed by the text parsers. This is done more by force of circumstance than by conviction: these transitions often happens with VizieR catalogs, which we want to support fully. One consequence of allowing these transitions is that the text parsers can get confused by columns which contain a valid integer in the first row and then switch to a string. Consider the following table:</p>

<pre>  xxx   yyy     zzz
  ----  ----    ----
  111   aaa     bbb
  ccc   222     ddd
</pre>
<p>The xxx column has an integer value in row one a string in row two, while the yyy column has the reverse. The parser will erroneously treat the first column as having data type int:</p>

<pre>  fundisp foo.tab
         XXX          YYY          ZZZ
  ---------- ------------ ------------
         111        'aaa'        'bbb'
  1667457792        '222'        'ddd'
</pre>
<p>while the second column is processed correctly. This situation can be avoided in any number of ways, all of which force the data type of the first column to be a string. For example, you can edit the file and explicitly quote the first row of the column:</p>

<pre>  xxx   yyy     zzz
  ----  ----    ----
  &quot;111&quot; aaa     bbb
  ccc   222     ddd
</pre>

<pre>  [sh] fundisp foo.tab
           XXX          YYY          ZZZ
  ------------ ------------ ------------
         '111'        'aaa'        'bbb'
         'ccc'        '222'        'ddd'
</pre>
<p>You can edit the file and explicitly set the data type of the first column:</p>

<pre>  xxx:3A   yyy  zzz
  ------   ---- ----
  111      aaa  bbb
  ccc      222  ddd
</pre>

<pre>  [sh] fundisp foo.tab
           XXX          YYY          ZZZ
  ------------ ------------ ------------
         '111'        'aaa'        'bbb'
         'ccc'        '222'        'ddd'
</pre>
<p>You also can explicitly set the column names and data types of all columns, without editing the file:</p>

<pre>  [sh] fundisp foo.tab'[TEXT(xxx:3A,yyy:3A,zzz:3a)]'
           XXX          YYY          ZZZ
  ------------ ------------ ------------
         '111'        'aaa'        'bbb'
         'ccc'        '222'        'ddd'
</pre>
<p>The issue of data type transitions (which to allow and which to disallow) is still under discussion.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
