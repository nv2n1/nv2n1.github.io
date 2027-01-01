---
title: "ares_parse_caa_reply(3)"
name: "ares_parse_caa_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_caa_reply/"
description: "ares_parse_caa_reply – Parse a reply to a DNS query of type CAA"
---

<p>ares_parse_caa_reply – Parse a reply to a DNS query of type CAA</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_caa_reply(const unsigned char* abuf, int alen,
                         struct ares_caa_reply **caa_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_caa_reply</b> function parses the response to a query of type CAA into a linked list (one element per sub-string) of <i>struct ares_caa_reply</i> The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>caa_out</i>. It is the caller's responsibility to free the resulting <i>caa_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b></p>
<p>The structure <i>ares_caa_reply(3)</i> contains the following fields:</p>

<pre>struct ares_caa_reply {
  struct ares_caa_reply *next;
  int                    critical;
  unsigned char         *property;
  size_t                 plength; /* plength excludes null */
  unsigned char         *value;
  size_t                 length;  /* length excludes null */
};</pre><h2>RETURN VALUES</h2>
<p><b>ares_parse_caa_reply</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The response was successfully parsed.</dd> 
<dt><b>ARES_EBADRESP</b></dt> 
<dd>The response was malformatted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The response did not contain an answer to the query.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;arpa/inet.h&gt;
#include &lt;time.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;netdb.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &quot;ares.h&quot;
static void dns_callback(void *arg,
                         int status,
                         int timeouts,
                         unsigned char *abuf,
                         int alen)
  {
    struct ares_caa_reply *caa_out;
    int err;
    err = ares_parse_caa_reply (abuf, alen, &amp;caa_out);
    if (err == ARES_SUCCESS)
      {
        struct ares_caa_reply *caa_curr;
        for (caa_curr=caa_out; caa_curr; caa_curr=caa_curr-&gt;next)
          printf (&quot;%s. CAA %i %s \&quot;%s\&quot;\n&quot;, arg,
                                            caa_curr-&gt;critical,
                                            caa_curr-&gt;property,
                                            caa_curr-&gt;value);
      }
    else
      {
        printf (&quot;err=%i\n&quot;, err);
      }
    ares_free_data (caa_out);
  }
static void main_loop(ares_channel_t **channel)
  {
    int nfds, count;
    fd_set readers, writers;
    struct timeval tv, *tvp;
    while (1)
      {
        FD_ZERO (&amp;readers);
        FD_ZERO (&amp;writers);
        nfds = ares_fds (*channel, &amp;readers, &amp;writers);
        if (nfds == 0)
          break;
        tvp = ares_timeout (*channel, NULL, &amp;tv);
        count = select (nfds, &amp;readers, &amp;writers, NULL, tvp);
        ares_process (*channel, &amp;readers, &amp;writers);
      }
  }
int main(int argc, char **argv)
  {
    const char *sversion;
    int iversion;
    int err;
    sversion = ares_version (&amp;iversion);
    printf (&quot;c-ares version %s\n&quot;, sversion);
    char *domain = &quot;wikipedia.org&quot;;
    if (argc &gt; 1)
      domain = argv[1];
    ares_channel_t *channel;
    if ((err = ares_init (&amp;channel)) != ARES_SUCCESS)
      {
        printf (&quot;ares_init() failed (%i)\n&quot;, err);
        exit (EXIT_FAILURE);
      }
    ares_query (channel, domain,
                1,   /* ns_c_in */
                257, /* T_CAA */
                dns_callback, domain);
    main_loop (&amp;channel);
    ares_destroy (channel);
    exit (EXIT_SUCCESS);
  }</pre> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.17.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_query/">ares_query</a></b>(3) <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a></b>(3)</p>
