---
title: "Bio::Graphics::FeatureFile(3)"
name: "bio-graphics-featurefile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-featurefile/"
description: "Bio::Graphics::FeatureFile – A set of Bio::Graphics features, stored in a file"
---

<p>Bio::Graphics::FeatureFile -- A set of Bio::Graphics features, stored in a file</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Graphics::FeatureFile;
 my $data  = Bio::Graphics::FeatureFile-&gt;new(-file =&gt; 'features.txt');
 # create a new panel and render contents of the file onto it
 my $panel = $data-&gt;new_panel;
 my $tracks_rendered = $data-&gt;render($panel);
 # or do it all in one step
 my ($tracks_rendered,$panel) = $data-&gt;render;
 # for more control, render tracks individually
 my @feature_types = $data-&gt;types;
 for my $type (@feature_types) {
    my $features = $data-&gt;features($type);
    my %options  = $data-&gt;style($type);
    $panel-&gt;add_track($features,%options);  # assuming we have a Bio::Graphics::Panel
 }
 # get individual settings
 my $est_fg_color = $data-&gt;setting(EST =&gt; 'fgcolor');
 # or create the FeatureFile by hand
 # add a type
 $data-&gt;add_type(EST =&gt; {fgcolor=&gt;'blue',height=&gt;12});
 # add a feature
 my $feature = Bio::Graphics::Feature-&gt;new(
                                             # params
                                          ); # or some other SeqI
 $data-&gt;add_feature($feature=&gt;'EST');</code></pre><h2>DESCRIPTION</h2>
<p>The Bio::Graphics::FeatureFile module reads and parses files that describe sequence features and their renderings. It accepts both GFF format and a more human-friendly file format described below. Once a FeatureFile object has been initialized, you can interrogate it for its consistuent features and their settings, or render the entire file onto a Bio::Graphics::Panel.</p>
<p>This module is a precursor of Jason Stajich's Bio::Annotation::Collection class, and fulfills a similar function of storing a collection of sequence features. However, it also stores rendering information about the features, and does not currently follow the CollectionI interface.</p> <h2>The File Format</h2>
<p>There are two types of entry in the file format: feature entries, and formatting entries. They can occur in any order. See the Appendix for a full example.</p> <h3>Formatting Entries</h3>
<p>Formatting entries are in the form:</p>

<pre> [Stanza Name]
 option1 = value1
 option2 = value2
 option3 = value3
 [Stanza Name 2]
 option1 = value1
 option2 = value2
 ...
</pre>
<p>There can be zero or more stanzas, each with a unique name. The names can contain any character except the [] characters. Each stanza consists of one or more option = value pairs, where the option and the value are separated by an &quot;=&quot; sign and optional whitespace. Values can be continued across multiple lines by indenting the continuation lines by one or more spaces, as in:</p>

<pre> [Named Genes]
 feature = gene
 glyph   = transcript2
 description = These are genes that have been named
   by the international commission on gene naming
   (The Hague).
</pre>
<p>Typically configuration stanzas will consist of several Bio::Graphics formatting options. A -option=&gt;$value pair passed to Bio::Graphics::Panel-&gt;<b>add_track()</b> becomes a &quot;option=value&quot; pair in the feature file.</p> <h3>Feature Entries</h3>
<p>Feature entries can take several forms. At their simplest, they look like this:</p>

<pre> Gene   B0511.1 Chr1:516..11208
</pre>
<p>This means that a feature of type &quot;Gene&quot; and name &quot;B0511.1&quot; occupies the range between bases 516 and 11208 on a sequence entry named Chr1. Columns are separated using whitespace (tabs or spaces). Embedded whitespace can be escaped using quote marks or backslashes:</p>

<pre> Gene &quot;My Favorite Gene&quot; Chr1:516..11208
</pre> <h3>Specifying Positions and Ranges</h3>
<p>A feature position is specified using a sequence ID (a genbank accession number, a chromosome name, a contig, or any other meaningful reference system, followed by a colon and a position range. Ranges are two integers separated by double dots or the hyphen. Examples: &quot;Chr1:516..11208&quot;, &quot;ctgA:1-5000&quot;. Negative coordinates are allowed, as in &quot;Chr1:-187..1000&quot;.</p>
<p>A discontinuous range (&quot;split location&quot;) uses commas to separate the ranges. For example:</p>

<pre> Gene B0511.1  Chr1:516..619,3185..3294,10946..11208
</pre>
<p>In the case of a split location, the sequence id only has to appear in front of the first range.</p>
<p>Alternatively, a split location can be indicated by repeating the features type and name on multiple adjacent lines:</p>

<pre> Gene   B0511.1 Chr1:516..619
 Gene   B0511.1 Chr1:3185..3294
 Gene   B0511.1 Chr1:10946..11208
</pre>
<p>If all the locations are on the same reference sequence, you can specify a default chromosome using a &quot;reference=&lt;seqid&gt;&quot;:</p>

<pre> reference=Chr1
 Gene   B0511.1 516..619
 Gene   B0511.1 3185..3294
 Gene   B0511.1 10946..11208
</pre>
<p>The default seqid is in effect until the next &quot;reference&quot; line appears.</p> <h3>Feature Tags</h3>
<p>Tags can be added to features by adding a fourth column consisting of &quot;tag=value&quot; pairs:</p>

<pre> Gene  B0511.1  Chr1:516..619,3185..3294 Note=&quot;Putative primase&quot;
</pre>
<p>Tags and their values take any form you want, and multiple tags can be separated by semicolons. You can also repeat tags multiple times:</p>

<pre> Gene  B0511.1  Chr1:516..619,3185..3294 GO_Term=GO:100;GO_Term=GO:2087
</pre>
<p>Several tags have special meanings:</p>

<pre> Tag     Meaning
 ---     -------
 Type    The primary tag for a subfeature.
 Score   The score of a feature or subfeature.
 Phase   The phase of a feature or subfeature.
 URL     A URL to link to (via the Bio::Graphics library).
 Note    A note to attach to the feature for display by the Bio::Graphics library.
</pre>
<p>For example, in the common case of an mRNA, you can use the &quot;Type&quot; tag to distinguish the parts of the mRNA into UTR and CDS:</p>

<pre> mRNA B0511.1 Chr1:1..100 Type=UTR
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
</pre>
<p>The top level feature's primary tag will be &quot;mRNA&quot;, and its subparts will have types UTR and CDS as indicated. Additional tags that are placed in the first line of the feature will be applied to the top level. In this example, the note &quot;Putative primase&quot; will be applied to the mRNA at the top level of the feature:</p>

<pre> mRNA B0511.1 Chr1:1..100 Type=UTR;Note=&quot;Putative primase&quot;
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
</pre> <h3>Feature Groups</h3>
<p>Features can be grouped so that they are rendered by the &quot;group&quot; glyph. To start a group, create a two-column feature entry showing the group type and a name for the group. Follow this with a list of feature entries with a blank type. For example:</p>

<pre> EST    yk53c10
        yk53c10.3       15000-15500,15700-15800
        yk53c10.5       18892-19154
</pre>
<p>This example is declaring that the ESTs named yk53c10.3 and yk53c10.5 belong to the same group named yk53c10.</p> <h3>Comments</h3>
<p>Lines that begin with the # sign are treated as comments and ignored. When a # sign appears within a line, everything to the right of the symbol is also ignored, unless it looks like an HTML fragment or an HTML color, e.g.:</p>

<pre> # this is ignored
 [Example]
 glyph   = generic   # this comment is ignored
 bgcolor = #FF0000
 link    = http://www.google.com/search?q=$name#results
</pre>
<p>Be careful, because the processing of # signs uses a regexp heuristic. To be safe, always put a space after the # sign to make sure it is treated as a comment.</p> <h3>The #include and #exec Directives</h3>
<p>The special comment &quot;#include 'filename'&quot; acts like the C preprocessor directive and will insert the comments of a named file into the position at which it occurs. Relative paths will be treated relative to the file in which the #include occurs. Nested #include directives (a #include located in a file that is itself an include file) are #allowed. You may also use one of the shell wildcard characters * and #? to include all matching files in a directory.</p>
<p>The following are examples of valid #include directives:</p>

<pre> #include &quot;/usr/local/share/my_directives.txt&quot;
 #include 'my_directives.txt'
 #include chromosome3_features.gff3
 #include gff.d/*.conf
</pre>
<p>You can enclose the file path in single or double quotes as shown above. If there are no spaces in the filename the quotes are optional. The #include directive is case insensitive, allowing you to use #INCLUDE or #Include if you prefer.</p>
<p>Include file processing is not very smart and will not catch all circular #include references. You have been warned!</p>
<p>The special comment &quot;#exec 'command'&quot; will spawn a shell and incorporate the output of the command into the configuration file. This command will be executed quite frequently, so it is suggested that any time-consuming processing that does not need to be performed on the fly each time should be cached in a local file.</p> <h3>METHODS</h3>
<dl> 
<dt>$version = Bio::Graphics::FeatureFile-&gt;version</dt> 
<dd>Return the version number -- needed for API checking by GBrowse</dd> 
<dt>$features = Bio::Graphics::FeatureFile-&gt;new(@args)</dt> 
<dd>Create a new Bio::Graphics::FeatureFile using @args to initialize the object. Arguments are -name=&gt;value pairs:  <pre>  Argument         Value
  --------         -----
   -file           Read data from a file path or filehandle.  Use
                   &quot;-&quot; to read from standard input.
   -text           Read data from a text scalar.
   -allow_whitespace If true, relax GFF2 and GFF3 parsing rules to allow
                   columns to be delimited by whitespace rather than
                   tabs.
   -map_coords     Coderef containing a subroutine to use for remapping
                   all coordinates.
   -smart_features Flag indicating that the features created by this
                   module should be made aware of the FeatureFile
                   object by calling their configurator() method.
   -safe           Indicates that the contents of this file is trusted.
                   Any option value that begins with the string &quot;sub {&quot;
                   or \&amp;subname will be evaluated as a code reference.
   -safe_world     If the -safe option is not set, and -safe_world
                   is set to a true value, then Bio::Graphics::FeatureFile
                   will evaluate &quot;sub {}&quot; options in a L&lt;Safe::World&gt;
                   environment with minimum permissions. Subroutines
                   will be able to access and interrogate 
                   Bio::DB::SeqFeature objects and perform basic Perl
                   operations, but will have no ability to load or
                   access other modules, to access the file system,
                   or to make system calls. This feature depends on
                   availability of the CPAN-installable L&lt;Safe::World&gt;
                   module.
    </pre> <p>The -file and -text arguments are mutually exclusive, and -file will supersede the other if both are present.</p> <p>-map_coords points to a coderef with the following signature:</p>  <pre>  ($newref,[$start1,$end1],[$start2,$end2]....)
            = coderef($ref,[$start1,$end1],[$start2,$end2]...)
    </pre> <p>See the Bio::Graphics::Browser (part of the generic genome browser package) for an illustration of how to use this to do wonderful stuff.</p> <p>The -smart_features flag is used by the generic genome browser to provide features with a way to access the link-generation code. See gbrowse for how this works.</p> <p>If the file is trusted, and there is an option named &quot;init_code&quot; in the [GENERAL] section of the file, it will be evaluated as perl code immediately after parsing. You can use this to declare global variables and subroutines for use in option values.</p> </dd> 
<dt>$features = Bio::Graphics::FeatureFile-&gt;new_from_cache(@args)</dt> 
<dd>Like <b>new()</b> but caches the parsed file in /tmp/bio_graphics_ff_cache_* (where * is the UID of the current user). This can speed up parsing tremendously for files that have many includes. <p>Note that the presence of an #exec statement always invalidates the cache and causes a full parse.</p> </dd> 
<dt>$mtime = Bio::Graphics::FeatureFile-&gt;file_mtime($path)</dt> 
<dd>Return the modification time of the indicated feature file without performing a full parse. This takes into account the various #include and #exec directives and returns the maximum mtime of any of the included files. Any #exec directive will return the current time. This is useful for caching the parsed data structure.</dd> 
<dt>($rendered,$panel,$tracks) = $features-&gt;render([$panel, $position_to_insert, $options, $max_bump, $max_label, $selector])</dt> 
<dd>Render features in the data set onto the indicated Bio::Graphics::Panel. If no panel is specified, creates one. <p>All arguments are optional.</p> <p>$panel is a Bio::Graphics::Panel that has previously been created and configured.</p> <p>$position_to_insert indicates the position at which to start inserting new tracks. The last current track on the panel is assumed.</p> <p>$options is a scalar used to control automatic expansion of the tracks. 0=auto, 1=compact, 2=expanded, 3=expand and label, 4=hyperexpand, 5=hyperexpand and label.</p> <p>$max_bump and $max_label indicate the maximum number of features before bumping and labeling are turned off.</p> <p>$selector is a code ref that can be used to filter which features to render. It receives a feature and should return true to include the feature and false to exclude it.</p> <p>In a scalar context returns the number of tracks rendered. In a list context, returns a three-element list containing the number of features rendered, the created panel, and an array ref of all the track objects created.</p> <p>Instead of a Bio::Graphics::Panel object, you can provide a hash reference containing the arguments that you would pass to Bio::Graphics::Panel-&gt;<b>new()</b>. For example, to render an SVG image, you could do this:</p>  <pre>  my ($tracks_rendered,$panel) = $data-&gt;render({-image_class=&gt;'GD::SVG'});
  print $panel-&gt;svg;
    </pre> </dd> 
<dt>$error = $features-&gt;error([$error])</dt> 
<dd>Get/set the current error message.</dd> 
<dt>$smart_features = $features-&gt;smart_features([$flag]</dt> 
<dd>Get/set the &quot;smart_features&quot; flag. If this is set, then any features added to the featurefile object will have their <b>configurator()</b> method called using the featurefile object as the argument.</dd> 
<dt>$flat = $features-&gt;allow_whitespace([$new_flag])</dt> 
<dd>If true, then GFF3 and GFF2 parsing is relaxed to allow whitespace to delimit the columns. Default is false.</dd> 
<dt>$features-&gt;add_feature($feature [=&gt;$type])</dt> 
<dd>Add a new Bio::FeatureI object to the set. If $type is specified, the object's <b>primary_tag()</b> will be set to that type. Otherwise, the method will use the feature's existing <b>primary_tag()</b> to index and store the feature.</dd> 
<dt>$features-&gt;add_type($type=&gt;$hashref)</dt> 
<dd>Add a new feature type to the set. The type is a string, such as &quot;EST&quot;. The hashref is a set of key=&gt;value pairs indicating options to set on the type. Example:  <pre>  $features-&gt;add_type(EST =&gt; { glyph =&gt; 'generic', fgcolor =&gt; 'blue'})
    </pre> <p>When a feature of type &quot;EST&quot; is rendered, it will use the generic glyph and have a foreground color of blue.</p> </dd> 
<dt>$features-&gt;set($type,$tag,$value)</dt> 
<dd>Change an individual option for a particular type. For example, this will change the foreground color of EST features to my favorite color:  <pre>  $features-&gt;set('EST',fgcolor=&gt;'chartreuse')
    </pre> </dd> 
<dt>$value = $features-&gt;setting($stanza =&gt; $option)</dt> 
<dd>In the two-element form, the <b>setting()</b> method returns the value of an option in the configuration stanza indicated by $stanza. For example:  <pre>  $value = $features-&gt;setting(general =&gt; 'height')
    </pre> <p>will return the value of the &quot;height&quot; option in the [general] stanza.</p> <p>Call with one element to retrieve all the option names in a stanza:</p>  <pre>  @options = $features-&gt;setting('general');
    </pre> <p>Call with no elements to retrieve all stanza names:</p>  <pre>  @stanzas = $features-&gt;setting;
    </pre> </dd>
</dl> <h3><b>fallback_setting()</b></h3>
<pre>  $value = $browser-&gt;setting(gene =&gt; 'fgcolor');
</pre>
<p>Tries to find the setting for designated label (e.g. &quot;gene&quot;) first. If this fails, looks in [TRACK DEFAULTS]. If this fails, looks in [GENERAL].</p>
<dl> 
<dt>$value = $features-&gt;code_setting($stanza=&gt;$option);</dt> 
<dd>This works like <b>setting()</b> except that it is also able to evaluate code references. These are options whose values begin with the characters &quot;sub {&quot;. In this case the value will be passed to an <b>eval()</b> and the resulting codereference returned. Use this with care!</dd> 
<dt>$value = $features-&gt;safe_setting($stanza=&gt;$option);</dt> 
<dd>This works like <b>code_setting()</b> except that it evaluates anonymous code references in a &quot;Safe::World&quot; compartment. This depends on the Safe::World module being installed and the -safe_world option being set to true during object construction.</dd> 
<dt>$flag = $features-&gt;safe([$flag]);</dt> 
<dd>This gets or sets and &quot;safe&quot; flag. If the safe flag is set, then calls to <b>setting()</b> will invoke <b>code_setting()</b>, allowing values that begin with the string &quot;sub {&quot; to be interpreted as anonymous subroutines. This is a potential security risk when used with untrusted files of features, so use it with care.</dd> 
<dt>$flag = $features-&gt;safe_world([$flag]);</dt> 
<dd>This gets or sets and &quot;safe_world&quot; flag. If the safe_world flag is set, then values that begin with the string &quot;sub {&quot; will be evaluated in a &quot;safe&quot; compartment that gives minimal access to the system. This is not a panacea for security risks, so use with care.</dd> 
<dt>$features-&gt;set_callback_source($type,$tag,$value)</dt> 
 
<dt>$features-&gt;get_callback_source($type,$tag)</dt> 
<dd>These routines are used internally to get and set the source of a sub {} callback.</dd> 
<dt>@args = $features-&gt;style($type)</dt> 
<dd>Given a feature type, returns a list of track configuration arguments suitable for suitable for passing to the Bio::Graphics::Panel-&gt;<b>add_track()</b> method.</dd> 
<dt>$glyph = $features-&gt;glyph($type);</dt> 
<dd>Return the name of the glyph corresponding to the given type (same as $features-&gt;setting($type=&gt;'glyph')).</dd> 
<dt>@types = $features-&gt;<b>configured_types()</b></dt> 
<dd>Return a list of all the feature types currently known to the feature file set. Roughly equivalent to:  <pre>  @types = grep {$_ ne 'general'} $features-&gt;setting;
    </pre> </dd> 
<dt>@types = $features-&gt;<b>types()</b></dt> 
<dd>This is similar to the previous method, but will return *all* feature types, including those that are not configured with a stanza.</dd> 
<dt>$features = $features-&gt;features($type)</dt> 
<dd>Return a list of all the feature types of type &quot;$type&quot;. If the featurefile object was created by parsing a file or text scalar, then the features will be of type Bio::Graphics::Feature (which follow the Bio::FeatureI interface). Otherwise the list will contain objects of whatever type you added with calls to <b>add_feature()</b>. <p>Two APIs:</p>  <pre>  1) original API:
      # Reference to an array of all features of type &quot;$type&quot;
      $features = $features-E&lt;gt&gt;features($type)
      # Reference to an array of all features of all types
      $features = $features-E&lt;gt&gt;features()
      # A list when called in a list context
      @features = $features-E&lt;gt&gt;features()
   2) Bio::Das::SegmentI API:
       @features = $features-E&lt;gt&gt;features(-type=&gt;['list','of','types']);
       # variants
       $features = $features-E&lt;gt&gt;features(-type=&gt;['list','of','types']);
       $features = $features-E&lt;gt&gt;features(-type=&gt;'a type');
       $iterator = $features-E&lt;gt&gt;features(-type=&gt;'a type',-iterator=&gt;1);
       $iterator = $features-E&lt;gt&gt;features(-type=&gt;'a type',-seq_id=&gt;$id,-start=&gt;$start,-end=&gt;$end);
    </pre> </dd> 
<dt>@features = $features-&gt;features($type)</dt> 
<dd>Return a list of all the feature types of type &quot;$type&quot;. If the featurefile object was created by parsing a file or text scalar, then the features will be of type Bio::Graphics::Feature (which follow the Bio::FeatureI interface). Otherwise the list will contain objects of whatever type you added with calls to <b>add_feature()</b>.</dd>
</dl> <h3>get_seq_stream</h3>
<pre> Title   : get_seq_stream
 Usage   : $stream = $s-&gt;get_seq_stream(@args)
 Function: get a stream of features that overlap this segment
 Returns : a Bio::SeqIO::Stream-compliant stream
 Args    : see below
 Status  : Public
</pre>
<p>This is the same as <b>feature_stream()</b>, and is provided for Bioperl compatibility. Use like this:</p>

<pre> $stream = $s-&gt;get_seq_stream('exon');
 while (my $exon = $stream-&gt;next_seq) {
    print $exon-&gt;start,&quot;\n&quot;;
 }
</pre> <h3>get_feature_by_name</h3>
<pre> Usage   : $db-&gt;get_feature_by_name(-name =&gt; $name)
 Function: fetch features by their name
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : the name of the desired feature
 Status  : public
</pre>
<p>This method can be used to fetch a named feature from the file.</p>
<p>The full syntax is as follows. Features can be filtered by their reference, start and end positions</p>

<pre>  @f = $db-&gt;get_feature_by_name(-name  =&gt; $name,
                                -ref   =&gt; $sequence_name,
                                -start =&gt; $start,
                                -end   =&gt; $end);
</pre>
<p>This method may return zero, one, or several Bio::Graphics::Feature objects.</p> <h3>search_notes</h3>
<pre> Title   : search_notes
 Usage   : @search_results = $db-&gt;search_notes(&quot;full text search string&quot;,$limit)
 Function: Search the notes for a text string
 Returns : array of results
 Args    : full text search string, and an optional row limit
 Status  : public
</pre>
<p>Each row of the returned array is a arrayref containing the following fields:</p>

<pre>  column 1     Display name of the feature
  column 2     The text of the note
  column 3     A relevance score.
</pre> <h3><b>get_feature_stream()</b>, <b>top_SeqFeatures()</b>, <b>all_SeqFeatures()</b></h3>
<p>Provided for compatibility with older BioPerl and/or Bio::DB::GFF APIs.</p>
<dl> 
<dt>@refs = $features-&gt;refs</dt> 
<dd>Return the list of reference sequences referred to by this data file.</dd> 
<dt>$min = $features-&gt;min</dt> 
<dd>Return the minimum coordinate of the leftmost feature in the data set.</dd> 
<dt>$max = $features-&gt;max</dt> 
<dd>Return the maximum coordinate of the rightmost feature in the data set.</dd> 
<dt>$mtime = $features-&gt;mtime</dt> 
 
<dt>$atime = $features-&gt;atime</dt> 
 
<dt>$ctime = $features-&gt;ctime</dt> 
 
<dt>$size = $features-&gt;size</dt> 
<dd>Returns <b>stat()</b> information about the data file, for featurefile objects created using the -file option. Size is in bytes. mtime, atime, and ctime are in seconds since the epoch.</dd> 
<dt>$label = $features-&gt;feature2label($feature)</dt> 
<dd>Given a feature, determines the configuration stanza that bests describes it. Uses the feature's <b>type()</b> method if it has it (DasI interface) or its <b>primary_tag()</b> method otherwise.</dd> 
<dt>$link = $features-&gt;link_pattern($linkrule,$feature,$panel)</dt> 
<dd>Given a feature, tries to generate a URL to link out from it. This uses the 'link' option, if one is present. This method is a convenience for the generic genome browser.</dd> 
<dt>$citation = $features-&gt;citation($feature)</dt> 
<dd>Given a feature, tries to generate a citation for it, using the &quot;citation&quot; option if one is present. This method is a convenience for the generic genome browser.</dd> 
<dt>$name = $features-&gt;name([$feature])</dt> 
<dd>Get/set the name of this feature set. This is a convenience method useful for keeping track of multiple feature sets.</dd>
</dl> <h2>Appendix -- Sample Feature File</h2>
<pre> # file begins
 [general]
 pixels = 1024
 bases = 1-20000
 reference = Contig41
 height = 12
 [mRNA]
 glyph = gene
 key   = Spliced genes
 [Cosmid]
 glyph = segments
 fgcolor = blue
 key = C. elegans conserved regions
 [EST]
 glyph = segments
 bgcolor= yellow
 connector = dashed
 height = 5;
 [FGENESH]
 glyph = transcript2
 bgcolor = green
 description = 1
 mRNA B0511.1 Chr1:1..100 Type=UTR;Note=&quot;putative primase&quot;
 mRNA B0511.1 Chr1:101..200,300..400,500..800 Type=CDS
 mRNA B0511.1 Chr1:801..1000 Type=UTR
 reference = Chr3
 Cosmid B0511   516..619
 Cosmid B0511   3185..3294
 Cosmid B0511   10946..11208
 Cosmid B0511   13126..13511
 Cosmid B0511   11394..11539
 EST    yk260e10.5      15569..15724
 EST    yk672a12.5      537..618,3187..3294
 EST    yk595e6.5       552..618
 EST    yk595e6.5       3187..3294
 EST    yk846e07.3      11015..11208
 EST    yk53c10
        yk53c10.3       15000..15500,15700..15800
        yk53c10.5       18892..19154
 EST    yk53c10.5       16032..16105
 SwissProt      PECANEX 13153-13656     Note=&quot;Swedish fish&quot;
 FGENESH        &quot;Predicted gene 1&quot;      1-205,518-616,661-735,3187-3365,3436-3846       &quot;Pfam domain&quot;
 # file ends
</pre> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::DB::SeqFeature::Store::FeatureFileLoader, Bio::Graphics::Feature, Bio::Graphics::FeatureFile</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
