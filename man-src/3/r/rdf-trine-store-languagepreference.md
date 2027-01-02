---
title: "RDF::Trine::Store::LanguagePreference(3)"
name: "rdf-trine-store-languagepreference"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-languagepreference/"
description: "RDF::Trine::Store::LanguagePreference – RDF Store proxy for filtering language tagged literals"
---

<p>RDF::Trine::Store::LanguagePreference – RDF Store proxy for filtering language tagged literals</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::LanguagePreference version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Store::LanguagePreference;</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Store::LanguagePreference provides a RDF::Trine::Store API to filter the statements made available from some underlying store object based on a users' language preferences (e.g. coming from an Accept-Language HTTP header value).</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store class.</p>
<dl> 
<dt>&quot;new ( $store, { $lang1 =&gt; $q1, $lang2 =&gt; $q2, ... } )&quot;</dt> 
<dd>Returns a new storage object that will act as a proxy for the $store object, filtering language literals based on the expressed language preferences.</dd> 
<dt>&quot;new_with_config ( $hashref )&quot;</dt> 
<dd>Returns a new storage object configured with a hashref with certain keys as arguments. <p>The &quot;storetype&quot; key must be &quot;LanguagePreference&quot; for this backend.</p> <p>The following key must also be used:</p> </dd>
</dl> <dl> 
<dt>&quot;store&quot;</dt> 
<dd>A configuration hash for the underlying store object.</dd> 
<dt>&quot;preferred_languages&quot;</dt> 
<dd>A hash reference mapping language tags to quality values in the range [0, 1]. The referent may be changed between operations to change the set of preferred languages used in statement matching.</dd>
</dl> 
<dl> 
<dt>&quot;new_with_config ( \%config )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied configuration hashref.</dd> 
<dt>&quot;language_preferences&quot;</dt> 
<dd>Returns a hash of the language preference quality values.</dd> 
<dt>language_preference( $lang )</dt> 
<dd>Return the quality value preference for the given language.</dd> 
<dt>&quot;update_language_preference( $lang =&gt; $qvalue )&quot;</dt> 
<dd>Update the quality value preference for the given language.</dd> 
<dt>&quot;get_statements ( $subject, $predicate, $object [, $context] )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;count_statements ( $subject, $predicate, $object, $context )&quot;</dt> 
<dd>Returns a count of all the statements matching the specified subject, predicate, object, and context. Any of the arguments may be undef to match any value.</dd> 
<dt>&quot;qvalueForLanguage ( $language, \%cache )&quot;</dt> 
<dd>Returns the q-value for $language based on the current language preference. %cache is used across multiple calls to this method for performance reasons.</dd> 
<dt>&quot;siteQValueForLanguage ( $language )&quot;</dt> 
<dd>Returns an implementation-specific q-value preference for the given $language. This method may be overridden by subclasses to control the default preferred language.</dd> 
<dt>availableLanguagesForStatement( $statement )</dt> 
<dd>Returns a list of language tags that are available in the underlying store for the given statement object. For example, if $statement represented the triple:  <pre> dbpedia:Los_Angeles rdf:label &quot;Los Angeles&quot;@en
    </pre> <p>and the underlying store contains the triples:</p>  <pre> dbpedia:Los_Angeles rdf:label &quot;Los Angeles&quot;@en
 dbpedia:Los_Angeles rdf:label &quot;ロサンゼルス&quot;@ja
 dbpedia:Los_Angeles rdf:label &quot;Лос-Анджелес&quot;@ru
    </pre> <p>then the return value would be &quot;('en', 'ja', 'ru')&quot;.</p> </dd> 
<dt>&quot;languagePreferenceAllowsStatement ( $statement, \%cache )&quot;</dt> 
<dd>Returns true if the $statement is allowed by the current language preference. %cache is used across multiple calls to this method for performance reasons.</dd> 
<dt>&quot;supports ( [ $feature ] )&quot;</dt> 
<dd>If $feature is specified, returns true if the feature is supported by the store, false otherwise. If $feature is not specified, returns a list of supported features.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
