---
title: "Pandoc::Release(3)"
name: "pandoc-release"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-release/"
description: "Pandoc::Release – get pandoc releases from GitHub"
---

<p>Pandoc::Release – get pandoc releases from GitHub</p> <h2>SYNOPSIS</h2>
<p>From command line:</p><pre><code>  # print latest release name
  perl -MPandoc::Release -E 'say latest-&gt;{name}'
  # download latest release unless already in ~/.pandoc/bin
  perl -MPandoc::Release -E 'latest-&gt;download'
  # download specific release and create symlink ~/.pandoc/bin/pandoc
  perl -MPandoc::Release -E 'get("2.7.3")-&gt;download-&gt;symlink'</code></pre><p>In Perl code:</p><pre><code>  use Pandoc::Release;
  my $release = get('2.1.3');   # get a specific release
  my $latest = latest;          # get a latest release
  # get multiple releases
  my @releases = list( since =&gt; '2.0', verbose =&gt; 1 );
  foreach my $release (@releases) {
      # print version number
      say $release-&gt;{tag_name};
      # download Debian package and executable
      $release-&gt;download( dir =&gt; './deb', bin =&gt; './bin' );
  }
  # download executable and use as temporary Pandoc object:
  my $pandoc = get('2.1.3)-&gt;download( bin =&gt; './bin' );</code></pre><h2>DESCRIPTION</h2>
<p>This utility module fetches information about pandoc releases via GitHub API. On Debian-bases systems, this module can update and switch locally installed pandoc versions if you add directory &quot;~/.pandoc/bin&quot; to your $PATH.</p>
<p>See pandoc-version for a command line script that makes use of this module.</p> <h2>FUNCTIONS</h2>
<p>All functions are exported by default.</p> <h3>get( $version, %options )</h3>
<p>Get a specific release by its version or die if the given version does not exist. Returns data as returned by GitHub releases API: &lt;https://developer.github.com/v3/repos/releases/#get-a-release-by-tag-name&gt;.</p> <h3>list( %options )</h3>
<p>Get a list of all pandoc releases, optionally &quot;since&quot; some version or within a version &quot;range&quot; such as &quot;!=1.16, &lt;=1.17&quot; or &quot;==2.1.2&quot;. See &quot;Version Ranges&quot; in CPAN::Meta::Spec for possible values. Option &quot;verbose&quot; will print URLs before each request. Option &quot;limit&quot; limits the maximum number of releases to be returned.</p> <h3>latest( %options )</h3>
<p>Get the latest release, optionally &quot;since&quot; some version or within a version &quot;range&quot;. Equivalent to method &quot;list&quot; with option &quot;limit =&gt; 1&quot;.</p> <h2>METHODS</h2> <h3>download( %options )</h3>
<p>Download the Debian release file for some architecture (e.g. &quot;amd64&quot;) Pandoc executables is then extracted to directory &quot;bin&quot; named by pandoc version number (e.g. &quot;pandoc-2.1.2&quot;). Skips downloading if an executable of this name is already found there. Returns a Pandoc instance if &quot;bin&quot; is not false or Pandoc::Version otherwise. Additional options:</p>
<dl> 
<dt>dir</dt> 
<dd>Where to download release files to. A temporary directory is used by default.</dd> 
<dt>arch</dt> 
<dd>System architecture, detected with &quot;dpkg --print-architecture&quot; by default.</dd> 
<dt>bin</dt> 
<dd>Where to extract pandoc binary to. By default set to &quot;~/.pandoc/bin&quot; on Unix (see Pandoc function &quot;pandoc_data_dir&quot;). Extraction of executables can be disabled by setting &quot;bin&quot; to a false value.</dd> 
<dt>symlink</dt> 
<dd>Create a symlink to the executable. This is just a shortcut for calling function &quot;symlink&quot; of Pandoc:  <pre>  $release-&gt;download( verbose =&gt; $v )-&gt;symlink( $l, verbose =&gt; $v )
  $release-&gt;download( verbose =&gt; $v, symlink =&gt; $l )   # equivalent
    </pre> </dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>verbose</dt> 
<dd>Print what's going on (disabled by default).</dd> 
<dt>token</dt> 
<dd>GitHub token &lt;https://github.com/settings/tokens&gt; to avoid rate limiting.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pandoc::Version</p>
<p>&lt;https://developer.github.com/v3/repos/releases/&gt;</p>
