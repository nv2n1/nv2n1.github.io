---
title: "Net::Amazon::S3::Client(3)"
name: "net-amazon-s3-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-client/"
description: "Net::Amazon::S3::Client – An easy-to-use Amazon S3 client"
---

<p>Net::Amazon::S3::Client – An easy-to-use Amazon S3 client</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        # Build Client instance
        my $client = Net::Amazon::S3::Client-&gt;new (
                # accepts all Net::Amazon::S3's arguments
                aws_access_key_id     =&gt; $aws_access_key_id,
                aws_secret_access_key =&gt; $aws_secret_access_key,
                retry                 =&gt; 1,
        );
        # or reuse an existing S3 connection
        my $client = Net::Amazon::S3::Client-&gt;new (s3 =&gt; $s3);
        # list all my buckets
        # returns a list of L&lt;Net::Amazon::S3::Client::Bucket&gt; objects
        my @buckets = $client-&gt;buckets;
        foreach my $bucket (@buckets) {
                print $bucket-&gt;name . "\n";
        }
        # create a new bucket
        # returns a L&lt;Net::Amazon::S3::Client::Bucket&gt; object
        my $bucket = $client-&gt;create_bucket(
                name                =&gt; $bucket_name,
                acl_short           =&gt; 'private',
                location_constraint =&gt; 'us-east-1',
        );
        # or use an existing bucket
        # returns a L&lt;Net::Amazon::S3::Client::Bucket&gt; object
        my $bucket = $client-&gt;bucket( name =&gt; $bucket_name );</code></pre><h2>DESCRIPTION</h2>
<p>The Net::Amazon::S3 module was written when the Amazon S3 service had just come out and it is a light wrapper around the APIs. Some bad API decisions were also made. The Net::Amazon::S3::Client, Net::Amazon::S3::Client::Bucket and Net::Amazon::S3::Client::Object classes are designed after years of usage to be easy to use for common tasks.</p>
<p>These classes throw an exception when a fatal error occurs. It also is very careful to pass an MD5 of the content when uploaded to S3 and check the resultant ETag.</p>
<p>WARNING: This is an early release of the Client classes, the APIs may change.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>s3</dt> 
<dd>Net::Amazon::S3 instance</dd> 
<dt>error_handler_class</dt> 
<dd>Error handler class name (package name), see Net::Amazon::S3::Error::Handler for more. Overrides one available in &quot;s3&quot;. <p>Default: Net::Amazon::S3::Error::Handler::Confess</p> </dd> 
<dt>error_handler</dt> 
<dd>Instance of error handler class.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>Net::Amazon::S3::Client can be constructed two ways.</p>
<p>Historically it wraps S3 API instance</p>

<pre>        use Net::Amazon::S3::Client;
        my $client = Net::Amazon::S3::Client-&gt;new (
                s3 =&gt; .... # Net::Amazon::S3 instance
        );
</pre> <h3>new (since v0.92)</h3>
<p>Since v0.92 explicit creation of S3 API instance is no longer necessary. Net::Amazon::S3::Client's constructor accepts same parameters as Net::Amazon::S3</p>

<pre>        use Net::Amazon::S3::Client v0.92;
        my $client = Net::Amazon::S3::Client-&gt;new (
                aws_access_key_id     =&gt; ...,
                aws_secret_access_key =&gt; ...,
                ...,
        );
</pre> <h3>buckets</h3>
<pre>  # list all my buckets
  # returns a list of L&lt;Net::Amazon::S3::Client::Bucket&gt; objects
  my @buckets = $client-&gt;buckets;
  foreach my $bucket (@buckets) {
    print $bucket-&gt;name . &quot;\n&quot;;
  }
</pre> <h3>create_bucket</h3>
<pre>  # create a new bucket
  # returns a L&lt;Net::Amazon::S3::Client::Bucket&gt; object
  my $bucket = $client-&gt;create_bucket(
    name                =&gt; $bucket_name,
    acl_short           =&gt; 'private',
    location_constraint =&gt; 'us-east-1',
  );
</pre> <h3>bucket</h3>
<pre>  # or use an existing bucket
  # returns a L&lt;Net::Amazon::S3::Client::Bucket&gt; object
  my $bucket = $client-&gt;bucket( name =&gt; $bucket_name );
</pre> <h3>bucket_class</h3>
<pre>  # returns string &quot;Net::Amazon::S3::Client::Bucket&quot;
  # subclasses will want to override this.
  my $bucket_class = $client-&gt;bucket_class
</pre> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
