---
title: "Locale::Po4a::Xml(3)"
name: "locale-po4a-xml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-xml/"
description: "Locale::Po4a::Xml – convert XML documents and derivates from/to PO files"
---

<p>Locale::Po4a::Xml – convert XML documents and derivates from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Xml is a module to help the translation of XML documents into other [human] languages. It can also be used as a base to build modules for XML-based documents.</p> <h2>TRANSLATING WITH PO4A::XML</h2>
<p>This module can be used directly to handle generic XML documents. This will extract all tag's content, and no attributes, since it's where the text is written in most XML based documents.</p>
<p>There are some options (described in the next section) that can customize this behavior. If this doesn't fit to your document format you're encouraged to write your own module derived from this, to describe your format's details. See the section <b>WRITING DERIVATE MODULES</b> below, for the process description.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>The global debug option causes this module to show the excluded strings, in order to see if it skips something important.</p>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>nostrip</b></dt> 
<dd>Prevents it to strip the spaces around the extracted strings.</dd> 
<dt><b>wrap</b></dt> 
<dd>Canonicalizes the string to translate, considering that whitespaces are not important, and wraps the translated document. This option can be overridden by custom tag options. See the <b>translated</b> option below.</dd> 
<dt><b>unwrap_attributes</b></dt> 
<dd>Attributes are wrapped by default. This option disables wrapping.</dd> 
<dt><b>caseinsensitive</b></dt> 
<dd>It makes the tags and attributes searching to work in a case insensitive way. If it's defined, it will treat &lt;BooK&gt;laNG and &lt;BOOK&gt;Lang as &lt;book&gt;lang.</dd> 
<dt><b>escapequotes</b></dt> 
<dd>Escape quotes in output strings. Necessary, for example, for creating string resources for use by Android build tools. <p>See also: https://developer.android.com/guide/topics/resources/string-resource.html</p> </dd> 
<dt><b>includeexternal</b></dt> 
<dd>When defined, external entities are included in the generated (translated) document, and for the extraction of strings. If it's not defined, you will have to translate external entities separately as independent documents.</dd> 
<dt><b>ontagerror</b></dt> 
<dd>This option defines the behavior of the module when it encounters invalid XML syntax (a closing tag which does not match the last opening tag). It can take the following values:</dd>
</dl> <dl> 
<dt><i>fail</i></dt> 
<dd>This is the default value. The module will exit with an error.</dd> 
<dt><i>warn</i></dt> 
<dd>The module will continue, and will issue a warning.</dd> 
<dt><i>silent</i></dt> 
<dd>The module will continue without any warnings.</dd>
</dl> <p>Be careful when using this option. It is generally recommended to fix the input file.</p> <dl> 
<dt><b>tagsonly</b></dt> 
<dd>Note: This option is deprecated. <p>Extracts only the specified tags in the <b>tags</b> option. Otherwise, it will extract all the tags except the ones specified.</p> </dd> 
<dt><b>doctype</b></dt> 
<dd>String that will try to match with the first line of the document's doctype (if defined). If it doesn't, a warning will indicate that the document might be of a bad type.</dd> 
<dt><b>addlang</b></dt> 
<dd>String indicating the path (e.g. &lt;bbb&gt;&lt;aaa&gt;) of a tag where a lang=&quot;...&quot; attribute shall be added. The language will be defined as the basename of the PO file without any .po extension.</dd> 
<dt><b>optionalclosingtag</b></dt> 
<dd>Boolean indicating whether closing tags are optional (as in HTML). By default, missing closing tags raise an error handled according to <b>ontagerror</b>.</dd> 
<dt><b>tags</b></dt> 
<dd>Note: This option is deprecated. You should use the <b>translated</b> and <b>untranslated</b> options instead. <p>Space-separated list of tags you want to translate or skip. By default, the specified tags will be excluded, but if you use the &quot;tagsonly&quot; option, the specified tags will be the only ones included. The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;) to say that the content of the tag &lt;aaa&gt; will only be translated when it's into a &lt;bbb&gt; tag.</p> <p>You can also specify some tag options by putting some characters in front of the tag hierarchy. For example, you can put <i>w</i> (wrap) or <i>W</i> (don't wrap) to override the default behavior specified by the global <b>wrap</b> option.</p> <p>Example: W&lt;chapter&gt;&lt;title&gt;</p> </dd> 
<dt><b>attributes</b></dt> 
<dd>Space-separated list of tag's attributes you want to translate. You can specify the attributes by their name (for example, &quot;lang&quot;), but you can prefix it with a tag hierarchy, to specify that this attribute will only be translated when it's in the specified tag. For example: &lt;bbb&gt;&lt;aaa&gt;lang specifies that the lang attribute will only be translated if it's in an &lt;aaa&gt; tag, and it's in a &lt;bbb&gt; tag.</dd> 
<dt><b>foldattributes</b></dt> 
<dd>Do not translate attributes in inline tags. Instead, replace all attributes of a tag by po4a-id=&lt;id&gt;. <p>This is useful when attributes shall not be translated, as this simplifies the strings for translators, and avoids typos.</p> </dd> 
<dt><b>customtag</b></dt> 
<dd>Space-separated list of tags which should not be treated as tags. These tags are treated as inline, and do not need to be closed.</dd> 
<dt><b>break</b></dt> 
<dd>Space-separated list of tags which should break the sequence. By default, all tags break the sequence. <p>The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;), if a tag (&lt;aaa&gt;) should only be considered when it's within another tag (&lt;bbb&gt;).</p> <p>Please note a tag should be listed in only one of the <b>break</b>, <b>inline</b> <b>placeholder</b>, or <b>customtag</b> setting string.</p> </dd> 
<dt><b>inline</b></dt> 
<dd>Space-separated list of tags which should be treated as inline. By default, all tags break the sequence. <p>The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;), if a tag (&lt;aaa&gt;) should only be considered when it's within another tag (&lt;bbb&gt;).</p> </dd> 
<dt><b>placeholder</b></dt> 
<dd>Space-separated list of tags which should be treated as placeholders. Placeholders do not break the sequence, but the content of placeholders is translated separately. <p>The location of the placeholder in its block will be marked with a string similar to:</p>  <pre>  &lt;placeholder type=\&quot;footnote\&quot; id=\&quot;0\&quot;/&gt;
    </pre> <p>The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;), if a tag (&lt;aaa&gt;) should only be considered when it's within another tag (&lt;bbb&gt;).</p> </dd> 
<dt><b>break-pi</b></dt> 
<dd>By default, Processing Instructions (i.e., &quot;&lt;? ... ?&gt;&quot; tags) are handled as inline tags. Pass this option if you want the PI to be handled as breaking tag. Note that unprocessed PHP tags are handled as Processing Instructions by the parser.</dd> 
<dt><b>nodefault</b></dt> 
<dd>Space separated list of tags that the module should not try to set by default in any category. <p>If you have a tag which has its default setting by the subclass of this module but you want to set alternative setting, you need to list that tag as a part of the <b>nodefault</b> setting string.</p> </dd> 
<dt><b>cpp</b></dt> 
<dd>Support C preprocessor directives. When this option is set, po4a will consider preprocessor directives as paragraph separators. This is important if the XML file must be preprocessed because otherwise the directives may be inserted in the middle of lines if po4a consider it belong to the current paragraph, and they won't be recognized by the preprocessor. Note: the preprocessor directives must only appear between tags (they must not break a tag).</dd> 
<dt><b>translated</b></dt> 
<dd>Space-separated list of tags you want to translate. <p>The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;), if a tag (&lt;aaa&gt;) should only be considered when it's within another tag (&lt;bbb&gt;).</p> <p>You can also specify some tag options by putting some characters in front of the tag hierarchy. This overrides the default behavior specified by the global <b>wrap</b> and <b>defaulttranslateoption</b> option.</p> </dd>
</dl> <dl> 
<dt><i>w</i></dt> 
<dd>Tags should be translated and content can be re-wrapped.</dd> 
<dt><i>W</i></dt> 
<dd>Tags should be translated and content should not be re-wrapped.</dd> 
<dt><i>i</i></dt> 
<dd>Tags should be translated inline.</dd> 
<dt><i>p</i></dt> 
<dd>Tags should be translated as placeholders.</dd>
</dl> <p>Internally, the XML parser only cares about these four options: <i>w</i> <i>W</i> <i>i</i> <i>p</i>.</p>
<p>* Tags listed in <b>break</b> are set to <i>w</i> or <i>W</i> depending on the <b>wrap</b> option.</p>
<p>* Tags listed in <b>inline</b> are set to <i>i</i>.</p>
<p>* Tags listed in <b>placeholder</b> are set to <i>p</i>.</p>
<p>* Tags listed in <b>untranslated</b> are without any of these options set.</p>
<p>You can verify actual internal parameter behavior by invoking <b>po4a</b> with <b>--debug</b> option.</p>
<p>Example: W&lt;chapter&gt;&lt;title&gt;</p>
<p>Please note a tag should be listed in either <b>translated</b> or <b>untranslated</b> setting string.</p> <dl> 
<dt><b>untranslated</b></dt> 
<dd>Space-separated list of tags you do not want to translate. <p>The tags must be in the form &lt;aaa&gt;, but you can join some (&lt;bbb&gt;&lt;aaa&gt;), if a tag (&lt;aaa&gt;) should only be considered when it's within another tag (&lt;bbb&gt;).</p> <p>Please note a translatable inline tag in an untranslated tag is treated as a translatable breaking tag, <i>i</i> setting is dropped and <i>w</i> or <i>W</i> is set depending on the <b>wrap</b> option.</p> </dd> 
<dt><b>defaulttranslateoption</b></dt> 
<dd>The default categories for tags that are not in any of the translated, untranslated, break, inline, or placeholder. <p>This is a set of letters as defined in <b>translated</b> and this setting is only valid for translatable tags.</p> </dd>
</dl> <h2>WRITING DERIVATIVE MODULES</h2> <h3>DEFINE WHAT TAGS AND ATTRIBUTES TO TRANSLATE</h3>
<p>The simplest customization is to define which tags and attributes you want the parser to translate. This should be done in the initialize function. First you should call the main initialize, to get the command-line options, and then, append your custom definitions to the options hash. If you want to treat some new options from command line, you should define them before calling the main initialize:</p>

<pre>  $self-&gt;{options}{'new_option'}='';
  $self-&gt;SUPER::initialize(%options);
  $self-&gt;{options}{'_default_translated'}.=' &lt;p&gt; &lt;head&gt;&lt;title&gt;';
  $self-&gt;{options}{'attributes'}.=' &lt;p&gt;lang id';
  $self-&gt;{options}{'_default_inline'}.=' &lt;br&gt;';
  $self-&gt;treat_options;
</pre>
<p>You should use the <b>_default_inline</b>, <b>_default_break</b>, <b>_default_placeholder</b>, <b>_default_translated</b>, <b>_default_untranslated</b>, and <b>_default_attributes</b> options in derivative modules. This allow users to override the default behavior defined in your module with command line options.</p> <h3>OVERRIDE THE DEFAULT BEHAVIOR WITH COMMAND LINE OPTIONS</h3>
<p>If you don't like the default behavior of this xml module and its derivative modules, you can provide command line options to change their behavior.</p>
<p>See <b>Locale::Po4a::Docbook</b>(3pm),</p> <h3>OVERRIDING THE found_string FUNCTION</h3>
<p>Another simple step is to override the function &quot;found_string&quot;, which receives the extracted strings from the parser, in order to translate them. There you can control which strings you want to translate, and perform transformations to them before or after the translation itself.</p>
<p>It receives the extracted text, the reference on where it was, and a hash that contains extra information to control what strings to translate, how to translate them and to generate the comment.</p>
<p>The content of these options depends on the kind of string it is (specified in an entry of this hash):</p>
<dl> 
<dt>type=&quot;tag&quot;</dt> 
<dd>The found string is the content of a translatable tag. The entry &quot;tag_options&quot; contains the option characters in front of the tag hierarchy in the module &quot;tags&quot; option.</dd> 
<dt>type=&quot;attribute&quot;</dt> 
<dd>Means that the found string is the value of a translatable attribute. The entry &quot;attribute&quot; has the name of the attribute.</dd>
</dl>
<p>It must return the text that will replace the original in the translated document. Here's a basic example of this function:</p>

<pre>  sub found_string {
    my ($self,$text,$ref,$options)=@_;
    $text = $self-&gt;translate($text,$ref,&quot;type &quot;.$options-&gt;{'type'},
      'wrap'=&gt;$self-&gt;{options}{'wrap'});
    return $text;
  }
</pre>
<p>There's another simple example in the new Dia module, which only filters some strings.</p> <h3>MODIFYING TAG TYPES (TODO)</h3>
<p>This is a more complex one, but it enables a (almost) total customization. It's based on a list of hashes, each one defining a tag type's behavior. The list should be sorted so that the most general tags are after the most concrete ones (sorted first by the beginning and then by the end keys). To define a tag type you'll have to make a hash with the following keys:</p>
<dl> 
<dt><b>beginning</b></dt> 
<dd>Specifies the beginning of the tag, after the &quot;&lt;&quot;.</dd> 
<dt><b>end</b></dt> 
<dd>Specifies the end of the tag, before the &quot;&gt;&quot;.</dd> 
<dt><b>breaking</b></dt> 
<dd>It says if this is a breaking tag class. A non-breaking (inline) tag is one that can be taken as part of the content of another tag. It can take the values false (0), true (1) or undefined. If you leave this undefined, you'll have to define the f_breaking function that will say whether a concrete tag of this class is a breaking tag or not.</dd> 
<dt><b>f_breaking</b></dt> 
<dd>It's a function that will tell if the next tag is a breaking one or not. It should be defined if the <b>breaking</b> option is not.</dd> 
<dt><b>f_extract</b></dt> 
<dd>If you leave this key undefined, the generic extraction function will have to extract the tag itself. It's useful for tags that can have other tags or special structures in them, so that the main parser doesn't get mad. This function receives a boolean that says if the tag should be removed from the input stream or not.</dd> 
<dt><b>f_translate</b></dt> 
<dd>This function receives the tag (in the <b>get_string_until()</b> format) and returns the translated tag (translated attributes or all needed transformations) as a single string.</dd>
</dl> <h2>INTERNAL FUNCTIONS used to write derivative parsers</h2> <h3>WORKING WITH TAGS</h3>
<dl> 
<dt><b>get_path()</b></dt> 
<dd>This function returns the path to the current tag from the document's root, in the form &lt;html&gt;&lt;body&gt;&lt;p&gt;. <p>An additional array of tags (without brackets) can be passed as argument. These path elements are added to the end of the current path.</p> </dd> 
<dt><b>tag_type()</b></dt> 
<dd>This function returns the index from the tag_types list that fits to the next tag in the input stream, or -1 if it's at the end of the input file. <p>Here, the tag has structure started by &lt; and end by &gt; and it can contain multiple lines.</p> <p>This works on the array &quot;@{$self-&gt;{TT}{doc_in}}&quot; holding input document data and reference indirectly via &quot;$self-&gt;shiftline()&quot; and &quot;$self-&gt;unshiftline($$)&quot;.</p> </dd> 
<dt>extract_tag($$)</dt> 
<dd>This function returns the next tag from the input stream without the beginning and end, in an array form, to maintain the references from the input file. It has two parameters: the type of the tag (as returned by tag_type) and a boolean, that indicates if it should be removed from the input stream. <p>This works on the array &quot;@{$self-&gt;{TT}{doc_in}}&quot; holding input document data and reference indirectly via &quot;$self-&gt;shiftline()&quot; and &quot;$self-&gt;unshiftline($$)&quot;.</p> </dd> 
<dt>get_tag_name(@)</dt> 
<dd>This function returns the name of the tag passed as an argument, in the array form returned by extract_tag.</dd> 
<dt><b>breaking_tag()</b></dt> 
<dd>This function returns a boolean that says if the next tag in the input stream is a breaking tag or not (inline tag). It leaves the input stream intact.</dd> 
<dt><b>treat_tag()</b></dt> 
<dd>This function translates the next tag from the input stream. Using each tag type's custom translation functions. <p>This works on the array &quot;@{$self-&gt;{TT}{doc_in}}&quot; holding input document data and reference indirectly via &quot;$self-&gt;shiftline()&quot; and &quot;$self-&gt;unshiftline($$)&quot;.</p> </dd> 
<dt>tag_in_list($@)</dt> 
<dd>This function returns a string value that says if the first argument (a tag hierarchy) matches any of the tags from the second argument (a list of tags or tag hierarchies). If it doesn't match, it returns 0. Else, it returns the matched tag's options (the characters in front of the tag) or 1 (if that tag doesn't have options).</dd>
</dl> <h3>WORKING WITH ATTRIBUTES</h3>
<dl> 
<dt>treat_attributes(@)</dt> 
<dd>This function handles the translation of the tags' attributes. It receives the tag without the beginning / end marks, and then it finds the attributes, and it translates the translatable ones (specified by the module option <b>attributes</b>). This returns a plain string with the translated tag.</dd>
</dl> <h3>WORKING WITH TAGGED CONTENTS</h3>
<dl> 
<dt><b>treat_content()</b></dt> 
<dd>This function gets the text until the next breaking tag (not inline) from the input stream. Translate it using each tag type's custom translation functions. <p>This works on the array &quot;@{$self-&gt;{TT}{doc_in}}&quot; holding input document data and reference indirectly via &quot;$self-&gt;shiftline()&quot; and &quot;$self-&gt;unshiftline($$)&quot;.</p> </dd>
</dl> <h3>WORKING WITH THE MODULE OPTIONS</h3>
<dl> 
<dt><b>treat_options()</b></dt> 
<dd>This function fills the internal structures that contain the tags, attributes and inline data with the options of the module (specified in the command-line or in the initialize function).</dd>
</dl> <h3>GETTING TEXT FROM THE INPUT DOCUMENT</h3>
<dl> 
<dt>get_string_until($%)</dt> 
<dd>This function returns an array with the lines (and references) from the input document until it finds the first argument. The second argument is an options hash. Value 0 means disabled (the default) and 1, enabled. <p>The valid options are:</p> </dd>
</dl> <dl> 
<dt><b>include</b></dt> 
<dd>This makes the returned array to contain the searched text</dd> 
<dt><b>remove</b></dt> 
<dd>This removes the returned stream from the input</dd> 
<dt><b>unquoted</b></dt> 
<dd>This ensures that the searched text is outside any quotes</dd> 
<dt><b>regex</b></dt> 
<dd>This denotes that the first argument is a regular expression rather than an plain string</dd>
</dl> 
<dl> 
<dt>skip_spaces(\@)</dt> 
<dd>This function receives as argument the reference to a paragraph (in the format returned by get_string_until), skips his heading spaces and returns them as a simple string.</dd> 
<dt>join_lines(@)</dt> 
<dd>This function returns a simple string with the text from the argument array (discarding the references).</dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>This module can translate tags and attributes.</p> <h2>TODO LIST</h2>
<p>DOCTYPE (ENTITIES)</p>
<p>There is a minimal support for the translation of entities. They are translated as a whole, and tags are not taken into account. Multilines entities are not supported and entities are always rewrapped during the translation.</p>
<p>MODIFY TAG TYPES FROM INHERITED MODULES (move the tag_types structure inside the $self hash?)</p> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Jordi Vilalta &lt;jvprat@gmail.com&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2004 Jordi Vilalta  &lt;jvprat@gmail.com&gt;
 Copyright © 2008-2009 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
