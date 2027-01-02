---
title: "Exporter::Easy(3)"
name: "exporter-easy"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-easy/"
description: "Exporter::Easy – Takes the drudgery out of Exporting symbols"
---

<p>Exporter::Easy – Takes the drudgery out of Exporting symbols</p> <h2>SYNOPSIS</h2>
<p>In module YourModule.pm:</p><pre><code>  package YourModule;
  use Exporter::Easy (
    OK =&gt; [ '$munge', 'frobnicate' ] # symbols to export on request
  );</code></pre><p>In other files which wish to use YourModule:</p><pre><code>  use ModuleName qw(frobnicate);      # import listed symbols
  frobnicate ($left, $right)          # calls YourModule::frobnicate</code></pre><h2>DESCRIPTION</h2>
<p>Exporter::Easy makes using Exporter easy. In its simplest case, it allows you to drop the boilerplate code that comes with using Exporter, so</p>

<pre>  require Exporter;
  use base qw( Exporter );
  use vars qw( @EXPORT );
  @EXPORT = ( 'init' );
</pre>
<p>becomes</p>

<pre>  use Exporter::Easy ( EXPORT =&gt; [ 'init' ] );
</pre>
<p>and more complicated situations where you use tags to build lists and more tags become easy, like this</p>

<pre>  use Exporter::Easy (
        EXPORT =&gt; [qw( init :base )],
        TAGS =&gt; [
                base =&gt; [qw( open close )],
                read =&gt; [qw( read sysread readline )],
                write =&gt; [qw( print write writeline )],
                misc =&gt; [qw( select flush )],
                all =&gt; [qw( :base :read :write :misc)],
                no_misc =&gt; [qw( :all !:misc )],
        ],
        OK =&gt; [qw( some other stuff )],
  );
</pre>
<p>This will set @EXPORT, @EXPORT_OK, @EXPORT_FAIL and %EXPORT_TAGS in the current package, add Exporter to that package's @ISA and do a &quot;use vars&quot; on all the variables mentioned. The rest is handled as normal by Exporter.</p> <h2>HOW TO USE IT</h2>
<p>Put</p>

<pre>        use Exporter::Easy ( KEY =&gt; value, ...);
</pre>
<p>in your package. Arguments are passes as key-value pairs, the following keys are available</p>
<dl> 
<dt>TAGS</dt> 
<dd>The value should be a reference to a list that goes like (TAG_NAME, TAG_VALUE, TAG_NAME, TAG_VALUE, ...), where TAG_NAME is a string and TAG_VALUE is a reference to an array of symbols and tags. For example  <pre>  TAGS =&gt; [
    file =&gt; [ 'open', 'close', 'read', 'write'],
    string =&gt; [ 'length', 'substr', 'chomp' ],
    hash =&gt; [ 'keys', 'values', 'each' ],
    all =&gt; [ ':file', ':string', ':hash' ],
    some =&gt; [':all', '!open', ':hash'],
  ]
    </pre> <p>This is used to fill the %EXPORT_TAGS in your package. You can build tags from other tags - in the example above the tag &quot;all&quot; will contain all the symbols from &quot;file&quot;, &quot;string&quot; and &quot;hash&quot;. You can also subtract symbols and tags - in the example above, &quot;some&quot; contains the symbols from all but with &quot;open&quot; removed and all the symbols from &quot;hash&quot; removed.</p> <p>The rule is that any symbol starting with a ':' is taken to be a tag which has been defined previously (if it's not defined you'll get an error). If a symbol is preceded by a '!' it will be subtracted from the list, otherwise it is added.</p> <p>If you try to redefine a tag you will also get an error.</p> <p>All the symbols which occur while building the tags are automatically added your package's @EXPORT_OK array.</p> </dd> 
<dt>OK</dt> 
<dd>The value should be a reference to a list of symbols and tags (which will be exapanded). These symbols will be added to the @EXPORT_OK array in your package. Using OK and and OK_ONLY together will give an error.</dd> 
<dt>OK_ONLY</dt> 
<dd>The value should be a reference to a list of symbols and tags (which will be exapanded). The @EXPORT_OK array in your package will contains only these symbols.. This totally overrides the automatic population of this array. If you just want to add some symbols to the list that Exporter::Easy has automatically built then you should use OK instead. Using OK_ONLY and OK together will give an error.</dd> 
<dt>EXPORT</dt> 
<dd>The value should be a reference to a list of symbol names and tags. Any tags will be expanded and the resulting list of symbol names will be placed in the @EXPORT array in your package. The tag created by the ALL key is not available at this stage.</dd> 
<dt>FAIL</dt> 
<dd>The value should be a reference to a list of symbol names and tags. The tags will be expanded and the resulting list of symbol names will be placed in the @EXPORT_FAIL array in your package. They will also be added to the @EXPORT_OK list.</dd> 
<dt>ALL</dt> 
<dd>The value should be the name of tag that doesn't yet exist. This tag will contain a list of all symbols which can be exported.</dd> 
<dt>ISA</dt> 
<dd>If you set this to 0 then Exporter will not be added to your @ISA list.</dd> 
<dt>VARS</dt> 
<dd>If this is set to 1 or not provided then all $, @ and % variables mentioned previously will be available to use in your package as if you had done a &quot;use vars&quot; on them. If it's set to a reference to a list of symbols and tags then only those symbols will be available. If it's set to 0 then you'll have to do your own &quot;use vars&quot; in your package.</dd>
</dl> <h2>PROCESSING ORDER</h2>
<p>We need take the information provided and build @EXPORT, @EXPORT_OK, @EXPORT_FAIL and %EXPORT_TAGS in the calling package. We may also need to build a tag with all of the symbols and to make all the variables useable under strict.</p>
<p>The arguments are processed in the following order: TAGS, EXPORT, OK, OK_ONLY and FAIL, ALL, VARS and finally ISA. This means you cannot use the tag created by ALL anywhere except in VARS (although vars defaults to using all symbols anyway).</p> <h2>SEE ALSO</h2>
<p>Exporter is the grandaddy of all Exporter modules, and bundled with Perl itself, unlike the rest of the modules listed here. Look at the documentation for this module to see more explanation of the OK, EXPORT and other variables.</p>
<p>Attribute::Exporter defines attributes which you use to mark which subs and variables you want to export, and how.</p>
<p>Exporter::Simple also uses attributes to control the export of functions and variables from your module.</p>
<p>Const::Exporter makes it easy to create a module that exports constants.</p>
<p>Constant::Exporter is another module that makes it easy to create modules that define and export constants.</p>
<p>Sub::Exporter is a &quot;sophisticated exporter for custom-built routines&quot;; it lets you provide generators that can be used to customise what gets imported when someone uses your module.</p>
<p>Exporter::Tiny provides the same features as Sub::Exporter, but relying only on core dependencies.</p>
<p>Exporter::Shiny is a shortcut for Exporter::Tiny that provides a more concise notation for providing optional exports.</p>
<p>Exporter::Declare provides syntactic sugar to make the export status of your functions part of their declaration. Kind of.</p>
<p>AppConfig::Exporter lets you export part of an AppConfig-based configuration.</p>
<p>Exporter::Lexical lets you export lexical subs from your module.</p>
<p>Constant::Exporter::Lazy lets you write a module that exports function-style constants, which are instantiated lazily.</p>
<p>Exporter::Auto will export everything from your module that it thinks is a public function (name doesn't start with an underscore).</p>
<p>Class::Exporter lets you export class methods as regular subroutines.</p>
<p>Xporter is like Exporter, but with persistent defaults and auto-ISA.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Exporter-Easy&gt;</p> <h2>AUTHOR</h2>
<p>Written by Fergal Daly &lt;fergal@esatclear.ie&gt;.</p> <h2>LICENSE</h2>
<p>Under the same license as Perl itself</p>
