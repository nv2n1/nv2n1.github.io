---
title: "Locale::Codes(3)"
name: "locale-codes"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-codes/"
description: "Locale::Codes – a distribution of modules to handle locale codes"
---

<p>Locale::Codes – a distribution of modules to handle locale codes</p> <h2>DESCRIPTION</h2>
<p><b>Locale-Codes</b> is a distribution containing a set of modules designed to work with sets of codes which uniquely identify something. For example, there are codes associated with different countries, different currencies, different languages, etc. These sets of codes are typically maintained in some standard.</p>
<p>This distribution provides a way to work with these lists of codes. Because the data from the various standards is not available in any sort of consistent API, access to the lists is not available in any direct fashion. To compensate for this, the list of codes is stored internally within this distribution, and the distribution is updated on a regular basis to include all known codes at that point in time. This does mean that it is necessary to keep this distribution up-to-date to keep up with the various changes that are made in the various standards.</p>
<p>Traditionally, a module has been created to work with each type of code sets. So, there is a module for working with country lists, one for currency lists, etc. Since version 3.00, all of these individual modules were written as wrappers around a central module (which was not intended to be used directly) which did all of the real work.</p>
<p>Starting with version 3.50, the central module was reworked slightly to provide an object-oriented interface. All of the modules for working with individual types of code sets were reworked to use the improved OO module, so the traditional interfaces still work as they always have. As a result, you are free to use the traditional functional (non-OO) interfaces, or to use the OO interface and bypass the wrapper modules entirely.</p>
<p>Both methods will be supported in the future, so use the one that is best suited to your needs.</p>
<p>Within each type, any number of code sets are allowed. For example, sets of country codes are maintained in several different locations including the ISO-3166 standard, the IANA, and by the United Nations. The lists of countries are similar, but not identical. Multiple code sets are supported, though trying to convert from one code set to another will not always work since the list of countries is not one-to-one.</p>
<p>All data in all of these modules comes directly from the original standards (or as close to direct as possible), so it should be up-to-date at the time of release.</p>
<p>I plan on releasing a new version several times a year to incorporate any changes made in the standards. However, I don't always know about changes that occur, so if any of the standards change, and you want a new release sooner, just email me and I'll get one out.</p> <h2>SYNOPSIS (OBJECT-ORIENTED INTERFACE)</h2>
<pre>   use Locale::Codes;
   or
   use Locale::Codes ':constants';
   $obj = new Locale::Codes 'country';
</pre> <h2>OBJECT-ORIENTED METHODS</h2>
<p>The following methods are available.</p>
<p>In all methods, when specifying a code set, the name (as a string) is always available.</p>
<p>Traditionally, you could also use a perl constant to specify the code set. In order to do so with the OO interface, you have to import the constants. To do that, load the module with:</p>

<pre>   use Locale::Codes ':constants';
</pre>
<dl> 
<dt><b>new ( [TYPE [,CODESET]] )</b></dt> 
<dd> <pre>   $obj = new Locale::Codes;
   $obj = new Locale::Codes 'country';
   $obj = new Locale::Codes 'country','alpha-3';
   $obj = new Locale::Codes 'country',LOCALE_COUNTRY_ALPHA_3;
    </pre> <p>This creates a new object that can access the data. If no type is specified (in the first argument), you must use the <b>type</b> method described below. No operations will work unless the type is specified.</p> <p>The second argument is the default code set to use. This is optional, as each type has a default code set. The default code set can be set using the <b>codeset</b> method below.</p> <p>The last example is only available if the constants were imported when the module was loaded.</p> </dd> 
<dt><b>show_errors ( FLAG )</b></dt> 
<dd> <pre>   $obj-&gt;show_errors(1);
   $obj-&gt;show_errors(0);
    </pre> <p>By default, error messages will be produced when bad data is passed to any method. By passing in '0', these will be turned off so that all failures will be silent.</p> </dd> 
<dt><b>type ( TYPE )</b></dt> 
<dd> <pre>   $obj-&gt;type($type)
    </pre> <p>This will set the type of codes that will be worked with. $type may be any of the recognized types of code sets, including:</p>  <pre>   country
   language
   currency
   script
   etc.
    </pre> <p>The list of valid types, and the code sets supported in each, are described in the Locale::Codes::Types document.</p> <p>This method can be called any number of times to toggle between different types of code sets.</p> </dd> 
<dt><b>codeset ( CODESET )</b></dt> 
<dd> <pre>   $obj-&gt;codeset($codeset);
    </pre> <p>This sets the default code set to use. The list of code sets available for each type are described in the Locale::Codes::Types document.</p> <p>In all other methods below, when an optional <b>CODESET</b> argument is omitted, it will default to this value.</p> </dd> 
<dt><b>code2name ( CODE [,CODESET] [,'retired'] )</b></dt> 
<dd> <pre>   $name = $obj-&gt;code2name($code [,$codeset] [,'retired']);
    </pre> <p>This functions take a code and returns a string which contains the name of the element identified. If the code is not a valid code in the <b>CODESET</b> specified then &quot;undef&quot; will be returned.</p> <p>The name of the element is the name as specified in the standard, and as a result, different variations of an element name may be returned for different values of <b>CODESET</b>.</p> <p>For example, the alpha-2 country code set defines the two-letter code &quot;bo&quot; to be &quot;Bolivia, Plurinational State of&quot;, whereas the alpha-3 code set defines the code 'bol' to be the country &quot;Bolivia (Plurinational State of)&quot;. So:</p>  <pre>   $obj-&gt;code2name('bo','alpha-2');
      =&gt; 'Bolivia, Plurinational State of'
   $obj-&gt;code2name('bol','alpha-3');
      =&gt; 'Bolivia (Plurinational State of)'
    </pre> <p>By default, only active codes will be used, but if the string 'retired' is passed in as an argument, both active and retired codes will be examined.</p> </dd> 
<dt><b>code2names ( CODE [,CODESET] )</b></dt> 
<dd> <pre>   @name = $obj-&gt;code2names($code [,$codeset]);
    </pre> <p>This functions take a code and returns a list of all names and aliases associated with that code.</p> <p>Only active codes may be used and only active names and aliases will be returned.</p> </dd> 
<dt><b>name2code ( NAME [,CODESET] [,'retired'] )</b></dt> 
<dd> <pre>   $code = $obj-&gt;name2code($name [,$codeset] [,'retired']);
    </pre> <p>This function takes the name of an element (or any of it's aliases) and returns the code that corresponds to it, if it exists. If <b>NAME</b> could not be identified as the name of one of the elements, then &quot;undef&quot; will be returned.</p> <p>The name is not case sensitive. Also, any known variation of a name may be passed in.</p> <p>For example, even though the country name returned using 'alpha-2' and 'alpha-3' country codes for Bolivia are different, either country name may be passed in since for each code set (in addition to the more common alias 'Bolivia'). So:</p>  <pre>   $obj-&gt;name2code('Bolivia, Plurinational State of','alpha-2');
      =&gt; bo
   $obj-&gt;name2code('Bolivia (Plurinational State of)','alpha-2');
      =&gt; bo
   $obj-&gt;name2code('Bolivia','alpha-2');
      =&gt; bo
    </pre> <p>By default, only active names will be used, but if the string 'retired' is passed in as an argument, both active and retired names will be examined.</p> </dd> 
<dt><b>code2code ( CODE [,CODESET] ,CODESET2 )</b></dt> 
<dd> <pre>   $code = $obj-&gt;code2code($code [,$codeset] ,$codeset2);
    </pre> <p>This function takes a code from one code set (<b>CODESET</b> or the default code set), and returns the corresponding code from another code set (<b>CODESET2</b>). <b>CODE</b> must exists in the code set specified by <b>CODESET</b> and must have a corresponding code in the code set specified by <b>CODESET2</b> or &quot;undef&quot; will be returned.</p>  <pre>   $obj-&gt;code2code('fin','alpha-3','alpha-2');
      =&gt; 'fi'
    </pre> <p>Note that this function does NOT support retired codes.</p> </dd> 
<dt><b>all_codes ( [CODESET] [,'retired'] )</b></dt> 
<dd> <pre>   @code = $obj-&gt;all_codes([$codeset] [,'retired']);
    </pre> <p>This returns a list of all code in the code set. The codes will be sorted.</p> <p>By default, only active codes will be returned, but if the string 'retired' is passed in as an argument, both active and retired codes will be returned.</p> </dd> 
<dt><b>all_names ( [CODESET] [,'retired'] )</b></dt> 
<dd> <pre>   @name = $obj-&gt;all_names([$codeset] [,'retired']);
    </pre> <p>This method returns a list of all elements names for which there is a corresponding code in the specified code set.</p> <p>The names returned are exactly as they are specified in the standard, and are sorted.</p> <p>Since not all elements are listed in all code sets, the list of elements may differ depending on the code set specified.</p> <p>By default, only active names will be returned, but if the string 'retired' is passed in as an argument, both active and retired names will be returned.</p> </dd>
</dl>
<p>The following additional methods are available and can be used to modify the code list data (and are therefore not generally useful).</p>
<dl> 
<dt><b>rename_code ( CODE ,NEW_NAME [,CODESET] )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;rename_code($code,$new_name [,$codeset]);
    </pre> <p>This method can be used to change the official name of an element. At that point, the name returned by the &quot;code2name&quot; method would be <b>NEW_NAME</b> instead of the name specified in the standard.</p> <p>The original name will remain as an alias.</p> <p>For example, the official country name for code 'gb' is 'United Kingdom'. If you want to change that, you might call:</p>  <pre>   $obj-&gt;rename_code('gb', 'Great Britain');
    </pre> <p>This means that calling code2name('gb') will now return 'Great Britain' instead of 'United Kingdom'.</p> <p>If any error occurs, a warning is issued and 0 is returned. An error occurs if <b>CODE</b> doesn't exist in the specified code set, or if <b>NEW_NAME</b> is already in use but for a different element.</p> <p>If the method succeeds, 1 is returned.</p> </dd> 
<dt><b>add_code ( CODE ,NAME [,CODESET] )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;add_code($code,$name [,$codeset]);
    </pre> <p>This method is used to add a new code and name to the data.</p> <p>Both <b>CODE</b> and <b>NAME</b> must be unused in the data set or an error occurs (though <b>NAME</b> may be used in a different data set).</p> <p>For example, to create the fictitious country named &quot;Duchy of Grand Fenwick&quot; with codes &quot;gf&quot; and &quot;fen&quot;, use the following:</p>  <pre>   $obj-&gt;add_code(&quot;fe&quot;,&quot;Duchy of Grand Fenwick&quot;,'alpha-2');
   $obj-&gt;add_code(&quot;fen&quot;,&quot;Duchy of Grand Fenwick&quot;,'alpha-3');
    </pre> <p>The return value is 1 on success, 0 on an error.</p> </dd> 
<dt><b>delete_code ( CODE [,CODESET] )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;delete_code($code [,$codeset]);
    </pre> <p>This method is used to delete a code from the data.</p> <p><b>CODE</b> must refer to an existing code in the code set.</p> <p>The return value is 1 on success, 0 on an error.</p> </dd> 
<dt><b>add_alias ( NAME ,NEW_NAME )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;add_alias($name,$new_name);
    </pre> <p>This method is used to add a new alias to the data. They do not alter the return value of the &quot;code2name&quot; function.</p> <p><b>NAME</b> must be an existing element name, and <b>NEW_NAME</b> must be unused or an error occurs.</p> <p>The return value is 1 on success, 0 on an error.</p> </dd> 
<dt><b>delete_alias ( NAME )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;delete_alias($name);
    </pre> <p>This method is used to delete an alias from the data. Once removed, the element may not be referred to by <b>NAME</b>.</p> <p><b>NAME</b> must be one of a list of at least two names that may be used to specify an element. If the element may only be referred to by a single name, you'll need to use the &quot;add_alias&quot; method to add a new alias first, or the &quot;remove_code&quot; method to remove the element entirely.</p> <p>If the alias is used as the name in any code set, one of the other names will be used instead. Predicting exactly which one will be used requires you to know the order in which the standards were read, which is not reliable, so you may want to use the &quot;rename_code&quot; method to force one of the alternate names to be used.</p> <p>The return value is 1 on success, 0 on an error.</p> </dd> 
<dt><b>replace_code ( CODE ,NEW_CODE [,CODESET] )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;replace_code($code,$new_code [,$codeset]);
    </pre> <p>This method is used to change the official code for an element. At that point, the code returned by the &quot;name2code&quot; method would be <b>NEW_CODE</b> instead of the code specified in the standard.</p> <p><b>NEW_CODE</b> may either be a code that is not in use, or it may be an alias for <b>CODE</b> (in which case, <b>CODE</b> becomes and alias and <b>NEW_CODE</b> becomes the &quot;real&quot; code).</p> <p>The original code is kept as an alias, so that the &quot;code2name&quot; routines will work with either the code from the standard or the new code.</p> <p>However, the &quot;all_codes&quot; method will only return the codes which are considered &quot;real&quot; (which means that the list of codes will now contain <b>NEW_CODE</b>, but will not contain <b>CODE</b>).</p> </dd> 
<dt><b>add_code_alias ( CODE ,NEW_CODE [,CODESET] )</b></dt> 
<dd> <pre>   $flag = $obj-&gt;add_code_alias($code,$new_code [,$codeset]);
    </pre> <p>This method adds an alias for the code. At that point, <b>NEW_CODE</b> and <b>CODE</b> will both work in the &quot;code2name&quot; method. However, the &quot;name2code&quot; method will still return the original code.</p> </dd> 
<dt><b>delete_code_alias ( CODE [,CODESET] )</b></dt> 
<dd>These routines delete an alias for the code. <p>These will only work if <b>CODE</b> is actually an alias. If it is the &quot;real&quot; code, it will not be deleted. You will need to use the &quot;rename_code&quot; method to switch the real code with one of the aliases, and then delete the alias.</p> </dd>
</dl> <h2>TRADITIONAL INTERFACES</h2>
<p>In addition the the primary OO module, the following modules are included in the distribution for the traditional way of working with code sets.</p>
<p>Each module will work with one specific type of code sets.</p>
<dl> 
<dt>Locale::Codes::Country, Locale::Country</dt> 
<dd>This includes support for country codes (such as those listed in ISO-3166) to specify the country. <p>Because this module was originally distributed as Locale::Country, it is also available under that name.</p> </dd> 
<dt>Locale::Codes::Language, Locale::Language</dt> 
<dd>This includes support for language codes (such as those listed in ISO-639) to specify the language. <p>Because this module was originally distributed as Locale::Language, it is also available under that name.</p> </dd> 
<dt>Locale::Codes::Currency, Locale::Currency</dt> 
<dd>This includes support for currency codes (such as those listed in ISO-4217) to specify the currency. <p>Because this module was originally distributed as Locale::Currency, it is also available under that name.</p> </dd> 
<dt>Locale::Codes::Script, Locale::Script</dt> 
<dd>This includes support for script codes (such as those listed in ISO-15924) to specify the script. <p>Because this module was originally distributed as Locale::Script, it is also available under that name.</p> </dd> 
<dt>Locale::Codes::LangExt</dt> 
<dd>This includes support for language extension codes (such as those listed in the IANA language registry) to specify the language extension.</dd> 
<dt>Locale::Codes::LangVar</dt> 
<dd>This includes support for language variation codes (such as those listed in the IANA language registry) to specify the language variation.</dd> 
<dt>Locale::Codes::LangFam</dt> 
<dd>This includes support for language family codes (such as those listed in ISO 639-5) to specify families of languages.</dd>
</dl>
<p>In addition to the modules above, there are a number of support modules included in the distribution. Any module not listed above falls into that category.</p>
<p>These modules are not intended to be used by programmers. They contain functions or data that are used by the modules listed above. No support of any kind is offered for using these modules directly. They may be modified at any time.</p> <h2>COMMON ALIASES</h2>
<p>As of version 2.00, the modules supported common variants of names.</p>
<p>For example, Locale::Country supports variant names for countries, and a few of the most common ones are included in the data. The country code for &quot;United States&quot; is &quot;us&quot;, so:</p>

<pre>   country2code('United States');
     =&gt; &quot;us&quot;
</pre>
<p>Now the following will also return 'us':</p>

<pre>   country2code('United States of America');
   country2code('USA');
</pre>
<p>Any number of common aliases may be included in the data, in addition to the names that come directly from the standards. If you have a common alias for a country, language, or any other of the types of codes, let me know and I'll add it, with some restrictions.</p>
<p>For example, the country name &quot;North Korea&quot; never appeared in any of the official sources (instead, it was &quot;Korea, North&quot; or &quot;Korea, Democratic People's Republic of&quot;. I would honor a request to add an alias &quot;North Korea&quot; since that's a very common way to specify the country (please don't request this... I've already added it).</p>
<p>On the other hand, a request to add Zaire as an alias for &quot;Congo, The Democratic Republic of&quot; will not be honored. The country's official name is no longer Zaire, so adding it as an alias violates the standard. Zaire was kept as an alias in versions of this module prior to 3.00, but it has been removed. Other aliases (if any) which no longer appear in any standard (and which are not common variations of the name in the standards) have also been removed.</p> <h2>RETIRED CODES</h2>
<p>Occasionally, a code is deprecated, but it may still be desirable to have access to it.</p>
<p>Although there is no way to see every code that has ever existed and been deprecated (since most codesets do not have that information available), as of version 3.20, every code which has ever been included in these modules can be referenced.</p>
<p>For more information, refer to the documentation on the code2name, name2code, all_codes, and all_names methods above.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Locale::Codes::Types</dt> 
<dd>The list of all code sets available for each type.</dd> 
<dt>Locale::Codes::Changes</dt> 
<dd>A history of changes made to this distribution.</dd>
</dl> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<dl> 
<dt><b>Relationship between code sets</b></dt> 
<dd>Because each code set uses a slightly different list of elements, and they are not necessarily one-to-one, there may be some confusion about the relationship between codes from different code sets. <p>For example, ISO 3166 assigns one code to the country &quot;United States Minor Outlying Islands&quot;, but the IANA codes give different codes to different islands (Baker Island, Howland Island, etc.).</p> <p>This may cause some confusion... I've done the best that I could do to minimize it.</p> </dd> 
<dt><b>Non-ASCII characters not supported</b></dt> 
<dd>Currently all names must be all ASCII. I plan on relaxing that limitation in the future.</dd>
</dl> <h2>BUGS AND QUESTIONS</h2>
<p>If you find a bug in Locale::Codes, please let me know. The best ways to contact me are:</p>
<dl> 
<dt>GitHub</dt> 
<dd>You can submit it as an issue on GitHub. This can be done at the following URL: <p>&lt;https://github.com/SBECK-github/Locale-Codes&gt;</p> <p>This is the preferred method. Please submit problems requests as GitHub issues if at all possible.</p> </dd> 
<dt>Direct email</dt> 
<dd>You are welcome to send it directly to me by email. The email address to use is: sbeck@cpan.org. <p>There is some discussion of discontinuing CPAN email, so please use this as a last resort. The GitHub method is strongly preferred. Also, because cpan.org addresses are published, they are used by a lot of spammers and phishers. Please include the name of the perl module in the subject line of ALL messages sent to my cpan.org address or it will likely be overlooked.</p> </dd>
</dl>
<p>Please do not use other means to report bugs (such as forums for a specific OS or Linux distribution) as it is impossible for me to keep up with all of them. These are the current methods that are guaranteed to notify me.</p>
<p>When filing a bug report, please include the following information:</p>
<dl> 
<dt><b>Locale::Codes version</b></dt> 
<dd>Please include the version of Locale::Codes you are using. You can get this by using the script:  <pre>   use Locale::Codes;
   print $Locale::Codes::VERSION,&quot;\n&quot;;
    </pre> </dd>
</dl>
<p>If you want to report missing or incorrect codes, you must be running the most recent version of Locale::Codes.</p>
<p>If you find any problems with the documentation (errors, typos, or items that are not clear), please send them to me. I welcome any suggestions that will allow me to improve the documentation.</p> <h2>AUTHOR</h2>
<p>Locale::Country and Locale::Language were originally written by Neil Bowers at the Canon Research Centre Europe (CRE). They maintained the distribution from 1997 to 2001.</p>
<p>Locale::Currency was originally written by Michael Hennecke and was modified by Neil Bowers for inclusion in the distribution.</p>
<p>From 2001 to 2004, maintenance was continued by Neil Bowers. He modified Locale::Currency for inclusion in the distribution. He also added Locale::Script.</p>
<p>From 2004-2009, the module was unmaintained.</p>
<p>In 2010, maintenance was taken over by Sullivan Beck (sbeck@cpan.org) with Neil Bower's permission. All problems or comments should be sent to him using any of the methods listed above.</p> <h2>COPYRIGHT</h2>
<pre>   Copyright (c) 1997-2001 Canon Research Centre Europe (CRE).
   Copyright (c) 2001      Michael Hennecke (Locale::Currency)
   Copyright (c) 2001-2010 Neil Bowers
   Copyright (c) 2010-2026 Sullivan Beck
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
