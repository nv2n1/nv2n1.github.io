---
title: "mongodb_table(5)"
name: "mongodb_table"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mongodb_table/"
description: "mongodb_table – Postfix MongoDB client configuration"
---

<p>mongodb_table – Postfix MongoDB client configuration</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" mongodb:/etc/postfix/filename
postmap -q - mongodb:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as MongoDB databases. To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>In order to use MongoDB lookups, define a MongoDB source as a lookup table in main.cf, for example:</p>
<pre>    alias_maps = mongodb:/etc/postfix/mongodb-aliases.cf</pre>
<p>In this example, the file /etc/postfix/mongodb-aliases.cf has the same format as the Postfix main.cf file, and can specify the parameters described below. It is also possible to have the configuration in main.cf; see &quot;OBSOLETE MAIN.CF PARAMETERS&quot; below.</p>
<p>It is strongly recommended to use proxy:mongodb, in order to reduce the number of database connections. For example:</p>
<pre>    alias_maps = proxy:mongodb:/etc/postfix/mongodb-aliases.cf</pre>
<p>Note: when using proxy:mongodb:/<i>file</i>, the file must be readable by the unprivileged postfix user (specified with the Postfix mail_owner configuration parameter).</p> <h2>MONGODB PARAMETERS</h2>

<dl> 
<dt><b>uri</b></dt> 
<dd>The URI of mongo server/cluster that Postfix will try to connect to and query from. Please see <pre>https://www.mongodb.com/docs/manual/reference/connection-string/</pre> <p>Example:</p> <pre>    uri = mongodb+srv://user:pass@loclhost:27017/mail</pre> </dd> 
<dt><b>dbname</b></dt> 
<dd>Name of the database to read the information from. Example: <pre>    dbname = mail</pre> </dd> 
<dt><b>collection</b></dt> 
<dd>Name of the collection (table) to read the information from. Example: <pre>    collection = mailbox</pre> </dd> 
<dt><b>query_filter</b></dt> 
<dd>The MongoDB query template used to search the database, where <b>%s</b> is a substitute for the email address that Postfix is trying to resolve. Please see: <pre>https://www.mongodb.com/docs/manual/tutorial/query-documents/</pre> <p>Example:</p> <pre>    query_filter = {&quot;$or&quot;: [{&quot;username&quot;: &quot;%s&quot;}, {&quot;alias.address&quot;: &quot;%s&quot;}], &quot;active&quot;: 1}</pre> <p>This parameter supports the following '%' expansions:</p> </dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character.</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the input key. The %s must appear in quotes, because all Postfix queries are strings containing (parts from) a domain or email address. Postfix makes no numerical queries.</dd> 
<dt><b>%u</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%u</b> is replaced by the local part of the address. Otherwise, <b>%u</b> is replaced by the entire search string.</dd> 
<dt><b>%d</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%d</b> is replaced by the domain part of the address.</dd> 
<dt><b>%[1-9]</b></dt> 
<dd>The patterns %1, %2, ... %9 are replaced by the corresponding most significant component of the input key's domain. If the input key is <i>user@mail.example.com</i>, then %1 is <b>com</b>, %2 is <b>example</b> and %3 is <b>mail</b>.</dd>
</dl> <dl> 
 
<dd>In the above substitutions, characters will be quoted as required by RFC 4627. For example, each double quote or backslash character will be escaped with a backslash characacter.</dd> 
<dt><b>projection</b></dt> 
<dd>Advanced MongoDB query projections. Please see: <pre>https://www.mongodb.com/docs/manual/tutorial/project-fields-from-query-results/</pre>  </dd>
</dl> <ul> <li>If <b>projection</b> is non-empty, then <b>result_attribute</b> must be empty.</li> <li>This implementation can extract information only from result fields that have type <b>string</b> (UTF8), <b>integer</b> (int32, int64) and <b>array</b>. Other result fields will be ignored with a warning. Please see: <pre>https://mongoc.org/libbson/current/bson_type_t.html</pre> </li> <li>As with <b>result_attribute</b>, the top-level _id field (type OID) is automatically removed from projection results.</li>
</ul> <dl> 
<dt><b>result_attribute</b></dt> 
<dd>Comma or whitespace separated list with the names of fields to be returned in a lookup result.  </dd>
</dl> <ul> <li>If <b>result_attribute</b> is non-empty, then <b>projection</b> must be empty.</li> <li>As with <b>projection</b>, the top-level _id field (type OID) is automatically removed from lookup results.</li>
</ul> <dl> 
<dt><b>result_format (default: </b><b>%s</b>)</dt> 
<dd>Format template applied to the result from <b>projection</b> or <b>result_attribute</b>. Most commonly used to append (or prepend) text to the result. This parameter supports the following '%' expansions:</dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character.</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the value of the result attribute. When result is empty it is skipped.</dd> 
<dt><b>%u</b></dt> 
<dd>When the result attribute value is an address of the form user@domain, <b>%u</b> is replaced by the local part of the address. When the result has an empty localpart it is skipped.</dd> 
<dt><b>%d</b></dt> 
<dd>When a result attribute value is an address of the form user@domain, <b>%d</b> is replaced by the domain part of the attribute value. When the result is unqualified it is skipped.</dd> 
<dt><b>%[SUD1-9]</b></dt> 
<dd>The upper-case and decimal digit expansions interpolate the parts of the input key rather than the result. Their behavior is identical to that described with <b>query_filter</b>, and in fact because the input key is known in advance, lookups whose key does not contain all the information specified in the result template are suppressed and return no results.</dd>
</dl> <dl> 
 
<dd>For example, using &quot;result_format = smtp:[%s]&quot; allows one to use a mailHost attribute as the basis of a <a href="/docs/linux/man/5-transport/">transport</a>(5) table. After applying the result format, multiple values are concatenated as comma separated strings. The expansion_limit parameter explained below allows one to restrict the number of values in the result, which is especially useful for maps that should return a single value. <p>The default value <b>%s</b> specifies that each attribute value should be used as is.</p> <p>NOTE: DO NOT put quotes around the result format! The result is not a JSON string.</p> </dd> 
<dt><b>domain (default: no domain list)</b></dt> 
<dd>This is a list of domain names, paths to files, or &quot;type:table&quot; databases. When specified, only fully qualified search keys with a *non-empty* localpart and a matching domain are eligible for lookup: 'user' lookups, bare domain lookups and &quot;@domain&quot; lookups are not performed. This can significantly reduce the query load on the backend database. Example: <pre>    domain = postfix.org, hash:/etc/postfix/searchdomains</pre> </dd> 
<dt><b>expansion_limit (default: 0)</b></dt> 
<dd>A limit on the total number of result elements returned (as a comma separated list) by a lookup against the map. A setting of zero disables the limit. Lookups fail with a temporary error if the limit is exceeded. Setting the limit to 1 ensures that lookups do not return multiple values.</dd>
</dl> <h2>OBSOLETE MAIN.CF PARAMETERS</h2>

<p>MongoDB parameters can also be defined in main.cf. Specify as MongoDB source a name that doesn't begin with a slash or a dot. The MongoDB parameters will then be accessible as the name you've given the source in its definition, an underscore, and the name of the parameter. For example, if a map is specified as &quot;mongodb:<i>mongodb_source</i>&quot;, the &quot;uri&quot; parameter would be defined in main.cf as &quot;<i>mongodb_source</i>_uri&quot;.</p>
<p>Note: with this form, passwords are written in main.cf, which is normally world-readable, and '$' in a mongodb parameter setting needs to be written as '$$'.</p> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table maintenance
postconf(5), configuration parameters</pre> <h2>README FILES</h2>

<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf</b> <b>html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
MONGODB_README, Postfix MONGODB client guide</pre> <h2>LICENSE</h2>

<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>MongoDB support was introduced with Postfix version 3.9.</p> <h2>AUTHOR(S)</h2>
<pre>Hamid Maadani (hamid@dexo.tech)
Dextrous Technologies, LLC
Edited by:
Wietse Venema
porcupine.org
Based on prior work by:
Stephan Ferraro
Aionda GmbH</pre>
