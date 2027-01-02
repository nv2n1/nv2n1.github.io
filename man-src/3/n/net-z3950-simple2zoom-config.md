---
title: "Net::Z3950::Simple2ZOOM::Config(3)"
name: "net-z3950-simple2zoom-config"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-z3950-simple2zoom-config/"
description: "Net::Z3950::Simple2ZOOM::Config – configuration file for the Simple2ZOOM gateway"
---

<p>Net::Z3950::Simple2ZOOM::Config – configuration file for the Simple2ZOOM gateway</p> <h2>SYNOPSIS</h2>
<pre><code> &lt;client&gt;
   &lt;authentication&gt;http://some.url/{user}/pwd={pass}&lt;authentication&gt;
   &lt;database name="srubooks"&gt;
     &lt;zurl&gt;http://z3950.loc.gov:7090/voyager&lt;/zurl&gt;
     &lt;option name="sru"&gt;get&lt;/option&gt;
     &lt;charset&gt;marc-8&lt;/charset&gt;
     &lt;search&gt;
       &lt;querytype&gt;cql&lt;/querytype&gt;
       &lt;map use="4"&gt;&lt;index&gt;title&lt;/index&gt;&lt;/map&gt;
       &lt;map use="1003"&gt;&lt;index&gt;creator&lt;/index&gt;&lt;/map&gt;
     &lt;/search&gt;
   &lt;/database&gt;
 &lt;/client&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The universal Swiss Army Gateway &quot;simple2zoom&quot; is configured by a single file, named on the command-line, and expressed in XML. This file specifies which back-end databases are supported, how the back-ends are contacted, what character-sets they provide records in, and how to map Z39.50 searches to CQL.</p>
<p>The structure of the file is pretty simple.</p> <h3>Top Level</h3>
<dl> 
<dt>&lt;client&gt;</dt> 
<dd>The top-level element is &lt;client&gt;. It contains a single optional &lt;authentication&gt; element, any number of &lt;database&gt; elements and a single optional &lt;search&gt; element. The second of these specifies how to interpret requests to search in the configured databases; the last provides query mapping specifications for dynamically specified databases.</dd> 
<dt>&lt;authentication&gt;</dt> 
<dd>This element contains a URL template, specifying the address of an HTTP authentication server. The template must include the special strings &quot;{user}&quot; and &quot;{pass}&quot;, which are substituted with the username and password supplied in the Init request, if any. The resulting URL is actioned and the result examined: any successful response (HTTP status 200) indicates that the username/password combination is acceptable, and that the session can continue; any other response (e.g. 401 Authorization Required) results in the Init request being refused with BIB-1 diagnostic 1014 (Init/AC: Authentication System error). <p>If the &lt;authentication&gt; element is omitted from the configuration, no authentication credentials are required, and any that are provided are ignored.</p> <p>(A trivial example of an authentication server script is included in the Simple2ZOOM distribution, as &quot;etc/sru-auth&quot;.)</p> </dd> 
<dt>&lt;database&gt;</dt> 
<dd>The &lt;database&gt; element carries a &quot;name&quot; attribute specifying the Z39.50 database name by which is it is known to clients. It contains several complex elements, and is discussed in more detail below.</dd> 
<dt>&lt;search&gt;</dt> 
<dd>Each &lt;search&gt; element, whether contained within a specific &lt;database&gt; (see below) or at the top level, consists of a single mandatory &lt;querytype&gt; element followed by any number of &lt;map&gt;s. The content of &lt;querytype&gt; indicates the type of query that should be sent to the back-end server, with Simple2ZOOM reposible for translating incoming queries as required into that format. At present, the only supported value is &quot;cql&quot;.</dd> 
<dt>&lt;map&gt;</dt> 
<dd>Each &lt;map&gt; element carries a &quot;use&quot; attribute, which is the numeric value of BIB-1 use attribute to be supported, and optionally contains a single &lt;index&gt; element which in turn contains the name of the corresponding CQL index. Type-1 searches against the specified BIB-1 access point are mapped to CQL searches against the specified index. <p>If the &lt;index&gt; is omitted within a &lt;map&gt;, then the generated CQL query term has no index specified. This can be useful for BIB-1 attributes such as 1016 (any) and 1035 (anywhere).</p> </dd>
</dl> <h3>Databases</h3>
<p>The &lt;database&gt; element which describes each database contains the following elements in the specified order.</p>
<p>In general, &lt;database&gt; entries are of two kinds: those connecting through to a Z39.50 database will have no &lt;search&gt; element, since no query mapping is necessary to translate an incoming Type-1 query; but those connecting to an SRU or SRW database will have a &lt;search&gt; element with &lt;querytype&gt; set to &quot;cql&quot; and containing information on how to map from specified BIB-1 use attributes to CQL indexes.</p>
<dl> 
<dt>&lt;zurl&gt;</dt> 
<dd>Contains the target address of the back-end database (e.g. &quot;tcp:z3950.indexdata.com/gils&quot; or &quot;http://z3950.loc.gov:7090/voyager&quot;).</dd> 
<dt>&lt;resultsetid&gt;</dt> 
<dd>Optional. If provided, it must take one of the following values, and if it is omitted then the value &quot;fallback&quot; is assumed:</dd>
</dl> <dl> 
<dt>&quot;id&quot;</dt> 
<dd>When queries are received that include references to existing result-sets, these are translated into result-set references using the &quot;cql.resultSetId&quot; index. It is an error if the server does not support this facility.</dd> 
<dt>&quot;search&quot;</dt> 
<dd>References to existing result-sets are rewritten as resubmissions of the query. This works on all servers, but does not reliably give precisely correct results if the database is updated between searches.</dd> 
<dt>&quot;fallback&quot;</dt> 
<dd>Result-set references are used when supported, but resubmissions of prior queries are used when this facility is unavailable.</dd>
</dl> 
<dl> 
<dt>&lt;nonamedresultsets&gt;</dt> 
<dd>This is optional. If provided, it is empty and indicates that the back-end database does not support named result sets.</dd> 
<dt>&lt;option&gt;</dt> 
<dd>There may be any number of these. Each &lt;option&gt; element carries a &quot;name&quot; attribute and contains a corresponding value. These are ZOOM options which are applied to the connection when it is first created, and can be used to control, for example, the desired &quot;elementSetName&quot; or &quot;schema&quot; of the records provided by the back-end. A particularly important option is &quot;sru&quot;, which may be set to &quot;get&quot;, &quot;post&quot; or &quot;soap&quot; to request vanilla SRU, SRU over POST and SRW respectively.</dd> 
<dt>&lt;charset&gt;</dt> 
<dd>Optional. Contains the name of the character-set in which the back-end target supplies records (e.g. &quot;marc-8&quot;)</dd> 
<dt>&lt;search&gt;</dt> 
<dd>Optional. Provides specifications for how to search the database, exactly like the top-level &lt;search&gt; element described above.</dd> 
<dt>&lt;schema&gt;</dt> 
<dd>Optional and repeatable: each element indicates special handling for when records are requested in a particular schema. See below.</dd> 
<dt>&lt;sutrs-record&gt;, &lt;usmarc-record&gt;, &lt;grs1-record&gt;.</dt> 
<dd>Optional. Provides specifications for how to construct records in the relevant syntaxes when they are requested by clients. <p>The format is the same in all cases: the specification contains a list of &lt;field&gt; elements, each of which has an &quot;xpath&quot; attribute and textual content. Records are built by accessing the data addressed by the specified XPath expressions, and encoding each as an element addressed as specified by the element content. The interpretation of the content is different for different record-syntaxes:</p> </dd>
</dl> <dl> 
<dt>SUTRS</dt> 
<dd>The content is ignored.</dd> 
<dt>USMARC</dt> 
<dd>The content indicates a MARC field by a string consisting of the following parts, in order: a three-digit field number; optionally a slash followed by the first indicator; optionally another slash followed by the second indicator; optionally a dollar sign followed by a subfield tag. In other words, MARC field specifications much match the regular expression &quot;/^\d\d\d(/w)?(/w?)(\$\w)?$/&quot;. It is impossible to specify the second indicator without the first, but a subfield may be specified along with zero, one or two indicators. <p>As usual, a few examples are worth any amount of explanation:</p>  <pre>        001
        260$c
        500$a
        100/1$a
        245/1/0$a
    </pre> </dd> 
<dt>GRS-1</dt> 
<dd>The content indicates an address within a GRS-1 record in the form of one or more consecutive (type,value) pairs, each enclosed in parentheses. For example, &quot;(1,14)&quot; would indicate an element of type 1 (tagSet-M) with value 14 (localControlNumber). A longer path such as &quot;(3,admin)(2,6)&quot; indicates an abstract field (tagSet-G element 6) within an &quot;admin&quot; sub-record.</dd>
</dl>  <h3>Schemas</h3>
<p>Each &lt;schema&gt; element is empty, but carries the following attributes, which are used to provide records to Z39.50 clients in MARC formats.</p>
<dl> 
<dt>oid</dt> 
<dd>Mandatory. This is the OID of a Z39.50 record-syntax which is to be handled by schema mapping. Requests in this database for this record-syntax are handled as specified. Example value: 1.2.840.10003.5.10</dd> 
<dt>sru</dt> 
<dd>Mandatory. This is the URI of an SRU/W schema which is requested from the SRU or SRW back-end in order to fulfill the request. Example value: &quot;info:srw/schema/1/marcxml-v1.1&quot;</dd> 
<dt>format</dt> 
<dd>Optional. Indicates which of the MARC variants is in use, so that the record can be formatted correctly. Defaults to &quot;MARC21&quot; if omitted. Example values: &quot;MARC21&quot;, &quot;USMARC&quot;, &quot;UNIMARC&quot;</dd> 
<dt>encoding</dt> 
<dd>Optional. Indicates which character-set to use for the formatted record. Defaults to &quot;UTF-8&quot; if omitted. Example values: &quot;UTF-8&quot;, &lt;MARC-8&gt;</dd>
</dl>
<p><b>NOTE</b> that in its current form this schema-mapping only works for the specific though common combination of Z39.50 front-end, SRU back-end and MARC record syntax.</p> <h2>CONFIGURATION FILE SCHEMA</h2>
<p>The Simple2ZOOM distribution includes, in the &quot;etc&quot; directory, an XML schema which can be used to validate configuration files. This schema is provided in four formats:</p>
<dl> 
<dt>simple2zoom.rnc</dt> 
<dd>Relax-NG compact format: a simple, elegant, terse and wholly comprehensible XML constraint language that you don't even need to learn in order to understand. This is the master version: the others are automatically generated from it.</dd> 
<dt>simple2zoom.rng</dt> 
<dd>Relax-NG XML format: the world seems to have this zany fetish that everything must be specified in XML, so Relax-NG has an XML syntax that corresponds trivially with the much nicer compact syntax. The principle value of this is that &quot;xmllint&quot; understands it.</dd> 
<dt>simple2zoom.dtd</dt> 
<dd>An old-fashioned DTD (document type definition).</dd> 
<dt>simple2zoom.xsd</dt> 
<dd>If you must.</dd>
</dl>
<p>Use whichever you like. For example,</p>

<pre> xmllint --relaxng simple2zoom.rng --noout test.xml
 xmllint --dtdvalid simple2zoom.dtd --noout test.xml
 xmllint --schema simple2zoom.xsd --noout test.xml
</pre> <h2>SEE ALSO</h2>
<p>The &quot;simple2zoom&quot; program.</p>
<p>The &quot;Net::Z3950::Simple2ZOOM&quot; module.</p> <h2>AUTHOR</h2>
<p>Mike Taylor &lt;mike@indexdata.com&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2007 by Index Data.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
