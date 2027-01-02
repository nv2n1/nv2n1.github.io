---
title: "WWW::Mediawiki::Client::Exceptions(3)"
name: "www-mediawiki-client-exceptions"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mediawiki-client-exceptions/"
description: "WWW::Mediawiki::Client::Exception – exception handling for WWW::Mediawiki::Client"
---

<p>WWW::Mediawiki::Client::Exception – exception handling for WWW::Mediawiki::Client</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mediawiki::Client::Exception;
  use Data::Dumper;
  # throw
  eval {
      WWW::Mediawiki::Client::LoginException-&gt;throw(
              error      =&gt; 'Something bad happened',
              res        =&gt; $res,
              cookie_jar =&gt; $cookie_jar,
          );
  };
  # catch
  if (UNIVERSAL::isa($@, 'WWW::Mediawiki::Client::LoginException') {
      print STDERR $@-&gt;error;
      print Dumper($@-&gt;res);
  }</code></pre><h2>DESCRIPTION</h2>
<p>A base class for WWW::Mediawiki::Client exceptions.</p> <h2>SUBCLASSES</h2> <h3>WWW::Mediawiki::Client::URLConstructionException</h3>
<p>Indicates a problem with the URL with which we to the Mediawiki server.</p> <h3>WWW::Mediawiki::Client::AuthException</h3>
<p>Indicates a problem with the provided authentication information</p> <h3>WWW::Mediawiki::Client::LoginException</h3>
<p>Indicates that login failed for an unknown reason</p>
<p><b>Fields:</b></p>
<dl> 
<dt>res</dt> 
<dd>For the apache response object returned by the attempt to log in.</dd> 
<dt>cookie_jar</dt> 
<dd>For the cookie jar which was returned by the attempt to log in.</dd>
</dl> <h3>WWW::Mediawiki::Client::CookieJarException</h3>
<p>Something went wrong saving or loading the cookie jar</p> <h3>WWW::Mediawiki::Client::FileAccessException</h3>
<p>Something went wrong saving or loading a file</p> <h3>WWW::Mediawiki::Client::FileTypeException</h3>
<p>The file which we attempted to operate on is not a .wiki file</p> <h3>WWW::Mediawiki::Client::AbsoluteFileNameException</h3>
<p>The file which we attempted to operate on is not a .wiki file</p> <h3>WWW::Mediawiki::Client::CommitMessageException</h3>
<p>There is a problem with the commit message</p> <h3>WWW::Mediawiki::Client::CommitException</h3>
<p>Something went wrong while committing a change</p> <h3>WWW::Mediawiki::Client::PageDoesNotExistException</h3>
<p>There is no such page, either here or on the server</p> <h3>WWW::Mediawiki::Client::UpdateNeededException</h3>
<p>The page on the server has changed since the local file was last updated</p> <h3>WWW::Mediawiki::Client::ConflictsPresentException</h3>
<p>An attempt was made to commit a file containing conflicts</p> <h3>WWW::Mediawiki::Client::CorruptedConfigFileException</h3>
<p>The configuration file cannot be parsed.</p> <h3>WWW::Mediawiki::Client::ServerPageException</h3>
<p>Something went wrong fetching the server page.</p>
<p><b>Throws:</b></p>
<dl> 
<dt>res</dt> 
<dd>The apache response object which was returned in the attempt to fetch the page.</dd>
</dl> <h3>WWW::Mediawiki::Client::ReadOnlyFieldException</h3>
<p>Client code tried to set a read-only field.</p> <h2>SEE ALSO</h2>
<p>Exception::Class</p> <h2>AUTHORS</h2>
<dl> 
<dt>Mark Jaroski &lt;mark@geekhive.net&gt;</dt> 
<dd>Author</dd> 
<dt>Bernhard Kaindl &lt;bkaindl@ffii.org&gt;</dt> 
<dd>Inspired the improvement in error handling and reporting.</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (c) 2004 Mark Jaroski.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
