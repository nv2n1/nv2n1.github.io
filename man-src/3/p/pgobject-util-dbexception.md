---
title: "PGObject::Util::DBException(3)"
name: "pgobject-util-dbexception"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgobject-util-dbexception/"
description: "PGObject::Util::DBException – Database errors occur sometimes for a variety of reasons, including bugs, environmental, security, or user access problems, or a variety of other reasons."
---

<pre>   PGObject::Util::DBException -- Database Exceptions for PGObject
</pre> <h2>VERSION</h2>
<pre>   2.4.0
</pre> <h2>SYNOPSIS</h2>
<pre><code>   use PGObject::Util::DBException;
   $dbh-&gt;execute(@args) || die 
       PGObject::Util::DBException-&gt;new($dbh, $query, @args);
   # if you need something without dbh:
   die PGObject::Util::DBException-&gt;internal($state, $string, $query, $args);
   # if $dbh is undef, then we assume it is a connection error and ask DBI
   # in a handler you can check
   try {
       some_db_func();
   } catch {
       if ($_-&gt;isa('PGObject::Util::DBException')){
           if ($_-&gt;{state} eq '23505') {
               warn "Duplicate data detected.";
           }
           log($_-&gt;log_msg);
           die $_;
       }
       else {
           die $_;
       }</code></pre><h2>DESCRIPTION</h2>
<p>Database errors occur sometimes for a variety of reasons, including bugs, environmental, security, or user access problems, or a variety of other reasons. For applications to appropriately handle database errors, it is often necessary to be able to act on categories of errors, while if we log errors for later analysis we want more information there. For debugging (or even logging) we might even want to capture stack traces in order to try to understand where errors came from. On the other hand, if we just want to display an error, we want to get an appropriate error string back.</p>
<p>This class provides both options. On one side, it provides data capture for logging, introspection, and analysis. On the other it provides a short string form for display purposes.</p>
<p>This is optimized around database errors. It is not intended to be a general exception class outside the database layer.</p>
<p>If &quot;Devel::StackTrace&quot; is loaded we also capture a stack trace.</p> <h3>Internal Error Codes</h3>
<p>In order to handle internal PGObject errors, we rely on the fact that no current SQL subclasses contian the letter 'A' which we will use to mean Application. We therefore take existing SQLState classes and use AXX (currently only A01 is used currently) to handle these errors.</p>
<dl> 
<dt>26A01</dt> 
<dd>Function not found. No function with the discovery criteria set was found.</dd> 
<dt>42A01</dt> 
<dd>Function not unique. Multiple functions for the discovery criteria were found.</dd>
</dl> <h3>Stack Traces</h3>
<p>If &quot;Devel::StackTrace&quot; is loaded, we will capture stack traces starting at the exception class call itself.</p>
<p>In order to be unobtrusive, these are stringified by default. This is to avoid problems of reference counting and lifecycle that can happen when capturing tracing information, If you want to capture the whole stack trace without stringification, then you can set the following variable to 0: &quot;PGObject::Util::DBException::STRINGIFY_STACKTRACE&quot;. Naturally this is best done using the &quot;local&quot; keyword.</p>
<p>Note that non-stringified stacktraces are <b>not</b> weakened and this can cause things like database handles to persist for longer than they ordinarily would. For this reason, turning off stringification is best reserved for cases where it is absolutely required.</p> <h2>CONSTRUCTORS</h2>
<p>All constructors are called exclusively via &quot;$class-&quot;method&gt; syntax.</p> <h3>internal($state, $errstr, $query, $args);</h3>
<p>Used for internal application errors. Creates an exception of this type with these attributes. This is useful for appication errors within the PGObject framework.</p> <h3>new($dbh, $query, @args)</h3>
<p>This creates a new exception object. The SQL State is taken from the $dbh database handle if it is defined, and the &quot;DBI&quot; module if it is not.</p> <h2>Stringificatoin</h2>
<p>This module provides two methods for string representation. The first, for human-focused error messages also overloads stringification generally. The second is primarily intended for logging purposes.</p> <h3>short_string</h3>
<p>The &quot;short_string&quot; method returns a short string of &quot;state: errstr&quot; for human presentation.</p> <h3>log_msg</h3>
<p>As its name suggests, &quot;log_msg&quot; aimes to provide full infomation for logging purposes.</p>
<p>The format here is:</p>

<pre>  STATE state, errstr
  Query: query
  Args: joun(',', @args)
  Trace: Stacktrace
</pre>
