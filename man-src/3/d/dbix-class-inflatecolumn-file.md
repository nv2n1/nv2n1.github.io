---
title: "DBIx::Class::InflateColumn::File(3)"
name: "dbix-class-inflatecolumn-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-inflatecolumn-file/"
description: "DBIx::Class::InflateColumn::File – DEPRECATED (superseded by DBIx::Class::InflateColumn::FS)"
---

<p>DBIx::Class::InflateColumn::File – DEPRECATED (superseded by DBIx::Class::InflateColumn::FS)</p> <h3>Deprecation Notice</h3>
<pre> This component has a number of architectural deficiencies that can quickly
 drive your filesystem and database out of sync and is not recommended for
 further use. It will be retained for backwards compatibility, but no new
 functionality patches will be accepted. Please consider using the much more
 mature and actively supported DBIx::Class::InflateColumn::FS. You can set
 the environment variable DBIC_IC_FILE_NOWARN to a true value to disable
 this warning.
</pre> <h2>SYNOPSIS</h2>
<p>In your DBIx::Class table class:</p><pre><code>    use base 'DBIx::Class::Core';
    __PACKAGE__-&gt;load_components(qw/InflateColumn::File/);
    # define your columns
    __PACKAGE__-&gt;add_columns(
        "id",
        {
            data_type         =&gt; "integer",
            is_auto_increment =&gt; 1,
            is_nullable       =&gt; 0,
            size              =&gt; 4,
        },
        "filename",
        {
            data_type           =&gt; "varchar",
            is_file_column      =&gt; 1,
            file_column_path    =&gt;'/tmp/uploaded_files',
            # or for a Catalyst application
            # file_column_path  =&gt; MyApp-&gt;path_to('root','static','files'),
            default_value       =&gt; undef,
            is_nullable         =&gt; 1,
            size                =&gt; 255,
        },
    );</code></pre><p>In your Catalyst::Controller class:</p><p>FileColumn requires a hash that contains IO::File as handle and the file's name as name.</p><pre><code>    my $entry = $c-&gt;model('MyAppDB::Articles')-&gt;create({
        subject =&gt; 'blah',
        filename =&gt; {
            handle =&gt; $c-&gt;req-&gt;upload('myupload')-&gt;fh,
            filename =&gt; $c-&gt;req-&gt;upload('myupload')-&gt;basename
        },
        body =&gt; '....'
    });
    $c-&gt;stash-&gt;{entry}=$entry;</code></pre><p>And Place the following in your TT template</p><pre><code>    Article Subject: [% entry.subject %]
    Uploaded File:
    &lt;a href="/static/files/[% entry.id %]/[% entry.filename.filename %]"&gt;File&lt;/a&gt;
    Body: [% entry.body %]</code></pre><p>The file will be stored on the filesystem for later retrieval. Calling delete on your resultset will delete the file from the filesystem. Retrevial of the record automatically inflates the column back to the set hash with the IO::File handle and filename.</p><h2>DESCRIPTION</h2>
<p>InflateColumn::File</p> <h2>METHODS</h2> <h3>_file_column_callback ($file,$ret,$target)</h3>
<p>Method made to be overridden for callback purposes.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
