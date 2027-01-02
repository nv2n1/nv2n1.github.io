---
title: "twine(1)"
name: "twine"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twine/"
description: "twine – Client to do uploads on pypi."
---

<p>twine – Client to do uploads on pypi.</p> <h2>DESCRIPTION</h2>
<p>This command is commonly used to upload python modules on pypi.org or compatible repositories.</p> <h2>NOTES ON PYPI.ORG</h2>
<p>This command can be used on multiple repositories. However the default is to use pypi.org, and since it is probably the most common use case, this section is dedicated to its otherwise undocumented quirks.</p>
<dl> 
<dt><b>Upload via token</b></dt> 
<dd>Username and password uploads are no longer supported on pypi.org. <br/> To upload authenticating with a token, the command looks like this: <br/> twine upload --username __token__ --password `cat .token` dist/</dd> 
<dt><b>Scope limited token</b></dt> 
<dd>Tokens can be obtained from the website of pypi.org. <br/> To create a token that is limited to a project that doesn't yet exist, a global token must be created, used to do the first upload of the project, then deleted from the website. At that point it will be possible to generate a token that has the scope of that project.</dd> 
<dt><b>Signing</b></dt> 
<dd>Signing is not allowed on pypi.org. <br/> Uploads that are signed are greeted by a warning email. The signature files are dropped. In the future they might cause the upload to fail.  </dd>
</dl> <h2>SYNOPSIS</h2>
<p>twine [-h] [--version] [--no-color] [&lt;command&gt;] [args]</p><h3>Options:</h3><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--no-color</b></dt> 
<dd>Disable coloured output.</dd>
</dl><h3>Commands:</h3><dl> 
<dt><b>check</b></dt> 

</dl><p>usage: twine check [-h] [--strict] dist [dist ...]</p><p>positional arguments: dist The distribution files to check, usually dist/*</p><p>options: -h, --help show this help message and exit --strict Fail on warnings</p><dl> 
<dt><b>register</b></dt> 

</dl><p>usage: twine register [-h] [-r REPOSITORY] [--repository-url REPOSITORY_URL] [--attestations] [-s] [--sign-with SIGN_WITH] [-i IDENTITY] [-u USERNAME] [-p PASSWORD] [--non-interactive] [-c COMMENT] [--config-file CONFIG_FILE] [--skip-existing] [--cert path] [--client-cert path] [--verbose] [--disable-progress-bar] package</p><p>register operation is not required with PyPI.org</p><p>positional arguments: package File from which we read the package metadata.</p><p>options: -h, --help show this help message and exit -r REPOSITORY, --repository REPOSITORY The repository (package index) to upload the package to. Should be a section in the config file (default: pypi). (Can also be set via TWINE_REPOSITORY environment variable.) --repository-url REPOSITORY_URL The repository (package index) URL to upload the package to. This overrides --repository. (Can also be set via TWINE_REPOSITORY_URL environment variable.) --attestations Upload each file's associated attestations. -s, --sign Sign files to upload using GPG. --sign-with SIGN_WITH GPG program used to sign uploads (default: gpg). -i IDENTITY, --identity IDENTITY GPG identity used to sign files. -u USERNAME, --username USERNAME The username to authenticate to the repository (package index) as. (Can also be set via TWINE_USERNAME environment variable.) -p PASSWORD, --password PASSWORD The password to authenticate to the repository (package index) with. (Can also be set via TWINE_PASSWORD environment variable.) --non-interactive Do not interactively prompt for username/password if the required credentials are missing. (Can also be set via TWINE_NON_INTERACTIVE environment variable.) -c COMMENT, --comment COMMENT The comment to include with the distribution file. --config-file CONFIG_FILE The .pypirc config file to use. --skip-existing Continue uploading files if one already exists. (Only valid when uploading to PyPI. Other implementations may not support this.) --cert path Path to alternate CA bundle (can also be set via TWINE_CERT environment variable). --client-cert path Path to SSL client certificate, a single file containing the private key and the certificate in PEM format. --verbose Show verbose output. --disable-progress-bar Disable the progress bar.</p><dl> 
<dt><b>upload</b></dt> 
<dd> <p>usage: twine upload [-h] [-r REPOSITORY] [--repository-url REPOSITORY_URL] [--attestations] [-s] [--sign-with SIGN_WITH] [-i IDENTITY] [-u USERNAME] [-p PASSWORD] [--non-interactive] [-c COMMENT] [--config-file CONFIG_FILE] [--skip-existing] [--cert path] [--client-cert path] [--verbose] [--disable-progress-bar] dist [dist ...]</p>  </dd>
</dl><p>positional arguments: dist The distribution files to upload to the repository (package index). Usually dist/* . May additionally contain a .asc file to include an existing signature with the file upload.</p><p>options: -h, --help show this help message and exit -r REPOSITORY, --repository REPOSITORY The repository (package index) to upload the package to. Should be a section in the config file (default: pypi). (Can also be set via TWINE_REPOSITORY environment variable.) --repository-url REPOSITORY_URL The repository (package index) URL to upload the package to. This overrides --repository. (Can also be set via TWINE_REPOSITORY_URL environment variable.) --attestations Upload each file's associated attestations. -s, --sign Sign files to upload using GPG. --sign-with SIGN_WITH GPG program used to sign uploads (default: gpg). -i IDENTITY, --identity IDENTITY GPG identity used to sign files. -u USERNAME, --username USERNAME The username to authenticate to the repository (package index) as. (Can also be set via TWINE_USERNAME environment variable.) -p PASSWORD, --password PASSWORD The password to authenticate to the repository (package index) with. (Can also be set via TWINE_PASSWORD environment variable.) --non-interactive Do not interactively prompt for username/password if the required credentials are missing. (Can also be set via TWINE_NON_INTERACTIVE environment variable.) -c COMMENT, --comment COMMENT The comment to include with the distribution file. --config-file CONFIG_FILE The .pypirc config file to use. --skip-existing Continue uploading files if one already exists. (Only valid when uploading to PyPI. Other implementations may not support this.) --cert path Path to alternate CA bundle (can also be set via TWINE_CERT environment variable). --client-cert path Path to SSL client certificate, a single file containing the private key and the certificate in PEM format. --verbose Show verbose output. --disable-progress-bar Disable the progress bar.</p><h2>ENVIRONMENT</h2>
<p>The following environment variables can be used instead of command line options.</p>
<dl> 
<dt><b>TWINE_USERNAME</b></dt> 
 
<dt><b>TWINE_PASSWORD</b></dt> 
 
<dt><b>TWINE_REPOSITORY_URL</b></dt> 
 
<dt><b>TWINE_REPOSITORY</b></dt> 
 
<dt><b>TWINE_CERT</b></dt> 
 
<dt><b>TWINE_NON_INTERACTIVE</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>twine(3)</b></p> <h2>AUTHOR</h2>
<p>This manual page was written for Debian by Salvo 'LtWorf' Tomaselli &lt;ltworf@debian.org&gt;, but may freely be used by others.</p>
