---
title: "twine(3)"
name: "twine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twine/"
description: "twine – twine Documentation"
---

<p>twine – twine Documentation</p>
<p>This project follows the semantic versioning &lt;https://packaging.python.org/en/latest/discussions/versioning/#semantic-versioning-vs-calendar-versioning&gt; and pre-release versioning &lt;https://packaging.python.org/en/latest/discussions/versioning/&gt; schemes recommended by the Python Packaging Authority.</p> <h2>TWINE 6.2.0 (2025-09-04)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Automatically refresh short-lived PyPI token in long running Trusted Publishing uploads. <p>In the event that a trusted publishing upload job is taking longer than the validity period of a trusted publishing token (15 minutes at the time of this writing), <i>and</i> we are already 10 minutes into that validity period, we will begin to attempt to replace the token on each subsequent request. (#1246 &lt;https://github.com/pypa/twine/issues/1246&gt;)</p> </dd>
</dl><h3>Bugfixes</h3> <ul> <li>Fix compatibility kludge for invalid License-File metadata entries emitted by build backends to work also with <b>packaging</b> version 24.0. (#1217 &lt;https://github.com/pypa/twine/issues/1217&gt;)</li> <li>Fix a couple of incorrectly rendered error messages. (#1224 &lt;https://github.com/pypa/twine/issues/1224&gt;)</li> <li><b>twine</b> now enforces <b>keyring &gt;= 21.2.0</b>, which was previously implicitly required by API usage. (#1229 &lt;https://github.com/pypa/twine/issues/1229&gt;)</li> <li><b>twine</b> now catches <b>configparser.Error</b> to prevent accidental leaks of secret tokens or passwords to the user's console. (#1240 &lt;https://github.com/pypa/twine/issues/1240&gt;)</li>
</ul><h3>Deprecations and Removals</h3> <dl> 
<dt>•</dt> 
<dd>Remove hacks that support <b>--skip-existing</b> for indexes other than PyPI and TestPyPI. <p>To date, these hacks continue to accrue and there have been numerous issues with them, not the least of which being that every time we update them, the paid index providers change things to break the compatibility we implement for them. Beyond that, these hacks do not work when text is internationalized in the response from the index provider.</p> <p>For a sample of past issues, see:</p> </dd>
</dl> <ul> <li>&lt;https://github.com/pypa/twine/issues/1251&gt;</li> <li>&lt;https://github.com/pypa/twine/issues/918&gt;</li> <li>&lt;https://github.com/pypa/twine/issues/856&gt;</li> <li>&lt;https://github.com/pypa/twine/issues/693&gt;</li> <li>&lt;https://github.com/pypa/twine/issues/332&gt; (#1251 &lt;https://github.com/pypa/twine/issues/1251&gt;)</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Remove support for MD5 digests during uploads. <p>This support was entirely vestigial, as MD5 is not a secure hash function and is not actually required on upload by PyPI.</p> <p>Indices that cross-reference the uploaded content with a digest should use the provided SHA-256 and/or BLAKE2 digests instead. (#1262 &lt;https://github.com/pypa/twine/issues/1262&gt;)</p> </dd>
</dl><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>#1247 &lt;https://github.com/pypa/twine/issues/1247&gt;</dd>
</dl><h2>TWINE 6.1.0 (2025-01-17)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Twine now has preliminary built-in support for Trusted Publishing &lt;https://docs.pypi.org/trusted-publishers/&gt; as an authentication mechanism. (#1194 &lt;https://github.com/pypa/twine/pull/1194&gt;)</dd>
</dl><h3>Deprecations and Removals</h3> <ul> <li>Remove support for <b>egg</b> and <b>wininst</b> distribution types. These are not accepted by PyPI and not produced by any modern build-backends. (#1195 &lt;https://github.com/pypa/twine/issues/1195&gt;)</li> <li>Twine no longer supports <b>.tar.bz2</b> source distributions. (#1200 &lt;https://github.com/pypa/twine/pull/1200&gt;)</li>
</ul><h3>Misc</h3> <ul> <li><b>packaging</b> is used instead of <b>pkginfo</b> for parsing and validating metadata. This aligns metadata validation to the one performed by PyPI. <b>packaging</b> version 24.0 or later is required. Support for metadata version 2.4 requires <b>packaging</b> 24.2 or later. <b>pkginfo</b> is not a dependency anymore. (#1180 &lt;https://github.com/pypa/twine/issues/1180&gt;)</li> <li>Use <b>&quot;source&quot;</b> instead of <b>None</b> as <b>pyversion</b> for <b>sdist</b> uploads. This is what PyPI (and most likely other package indexes) expects. (#1191 &lt;https://github.com/pypa/twine/issues/1191&gt;)</li>
</ul><h2>TWINE 6.0.1 (2024-11-30)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fixed a regression where <b>twine check</b> would fail to expand wildcards, e.g. <b>twine check 'dist/*'</b>. (#1188 &lt;https://github.com/pypa/twine/issues/1188&gt;)</dd>
</dl><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>#1184 &lt;https://github.com/pypa/twine/issues/1184&gt;</dd>
</dl><h2>TWINE 6.0.0 (2024-11-29)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Restore support for pkginfo 1.11 (#1116 &lt;https://github.com/pypa/twine/issues/1116&gt;)</dd>
</dl><h3>Deprecations and Removals</h3> <dl> 
<dt>•</dt> 
<dd>Username for PyPI and Test PyPI now defaults to __token__ but no longer overrides a username configured in the environment or supplied on the command line. Workflows still supplying anything other than __token__ for the username when uploading to PyPI or Test PyPI will now fail. Either supply __token__ or do not supply a username at all. (#1121 &lt;https://github.com/pypa/twine/issues/1121&gt;)</dd>
</dl><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>#1024 &lt;https://github.com/pypa/twine/issues/1024&gt;</dd>
</dl><h2>TWINE 5.1.1 (2024-06-26)</h2> <h3>Bugfixes</h3> <ul> <li>Resolve DeprecationWarnings when extracting <b>twine</b> metadata. (#1115 &lt;https://github.com/pypa/twine/issues/1115&gt;)</li> <li>Fix bug for Repository URLs with auth where the port was lost. When attempting to prevent printing authentication credentials in URLs provided with username and password, we did not properly handle the case where the URL also contains a port (when reconstructing the URL). This is now handled and tested to ensure no regressions. (#fix-repo-urls-with-auth-and-port &lt;https://github.com/pypa/twine/issues/fix-repo-urls-with-auth-and-port&gt;)</li>
</ul><h2>TWINE 5.1.0 (2024-05-15)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Add the experimental <b>--attestations</b> flag. (#1095 &lt;https://github.com/pypa/twine/issues/1095&gt;)</dd>
</dl><h2>TWINE 5.1.0 (2024-05-15)</h2> <h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>#1104 &lt;https://github.com/pypa/twine/issues/1104&gt;</dd>
</dl><h2>TWINE 5.0.0 (2024-02-10)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Use <b>email.message</b> instead of <b>cgi</b> as <b>cgi</b> has been deprecated (#969 &lt;https://github.com/pypa/twine/issues/969&gt;)</dd>
</dl><h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Remove support for usernames other than <b>__token__</b> when uploading to PyPI and TestPyPI (#1040 &lt;https://github.com/pypa/twine/issues/1040&gt;)</dd>
</dl><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>#931 &lt;https://github.com/pypa/twine/issues/931&gt;, #991 &lt;https://github.com/pypa/twine/issues/991&gt;, #1028 &lt;https://github.com/pypa/twine/issues/1028&gt;</dd>
</dl><h2>TWINE 4.0.2 (2022-11-30)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Remove deprecated function to fix <b>twine check</b> with pkginfo 1.9.0. (#941 &lt;https://github.com/pypa/twine/issues/941&gt;)</dd>
</dl><h2>TWINE 4.0.1 (2022-06-01)</h2> <h3>Bugfixes</h3> <ul> <li>Improve logging when keyring fails. (#890 &lt;https://github.com/pypa/twine/issues/890&gt;)</li> <li>Reconfigure root logger to show all log messages. (#896 &lt;https://github.com/pypa/twine/issues/896&gt;)</li>
</ul><h2>TWINE 4.0.0 (2022-03-31)</h2> <h3>Features</h3> <ul> <li>Drop support for Python 3.6. (#869 &lt;https://github.com/pypa/twine/issues/869&gt;)</li> <li>Use Rich to add color to <b>upload</b> output. (#851 &lt;https://github.com/pypa/twine/issues/851&gt;)</li> <li>Use Rich to add color to <b>check</b> output. (#874 &lt;https://github.com/pypa/twine/issues/874&gt;)</li> <li>Use Rich instead of tqdm for upload progress bar. (#877 &lt;https://github.com/pypa/twine/issues/877&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Remove Twine's dependencies from the <b>User-Agent</b> header when uploading. (#871 &lt;https://github.com/pypa/twine/issues/871&gt;)</li> <li>Improve detection of disabled BLAKE2 hashing due to FIPS mode. (#879 &lt;https://github.com/pypa/twine/issues/879&gt;)</li> <li>Restore warning for missing <b>long_description</b>. (#887 &lt;https://github.com/pypa/twine/issues/887&gt;)</li>
</ul><h2>TWINE 3.8.0 (2022-02-02)</h2> <h3>Features</h3> <ul> <li>Add <b>--verbose</b> logging for querying keyring credentials. (#849 &lt;https://github.com/pypa/twine/issues/849&gt;)</li> <li>Log all upload responses with <b>--verbose</b>. (#859 &lt;https://github.com/pypa/twine/issues/859&gt;)</li> <li>Show more helpful error message for invalid metadata. (#861 &lt;https://github.com/pypa/twine/issues/861&gt;)</li>
</ul><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Require a recent version of urllib3. (#858 &lt;https://github.com/pypa/twine/issues/858&gt;)</dd>
</dl><h2>TWINE 3.7.1 (2021-12-07)</h2> <h3>Improved Documentation</h3> <dl> 
<dt>•</dt> 
<dd>Fix broken link to packaging tutorial. (#844 &lt;https://github.com/pypa/twine/issues/844&gt;)</dd>
</dl><h2>TWINE 3.7.0 (2021-12-01)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Add support for core metadata version 2.2, defined in PEP 643. (#833 &lt;https://github.com/pypa/twine/issues/833&gt;)</dd>
</dl><h2>TWINE 3.6.0 (2021-11-10)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Add support for Python 3.10. (#827 &lt;https://github.com/pypa/twine/issues/827&gt;)</dd>
</dl><h2>TWINE 3.5.0 (2021-11-02)</h2> <h3>Features</h3> <ul> <li>Show more helpful messages for invalid passwords. (#815 &lt;https://github.com/pypa/twine/issues/815&gt;)</li> <li>Allow the <b>--skip-existing</b> option to work with GCP Artifact Registry. (#823 &lt;https://github.com/pypa/twine/issues/823&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Add a helpful error message when an upload fails due to missing a trailing slash in the URL. (#812 &lt;https://github.com/pypa/twine/issues/812&gt;)</li> <li>Generalize <b>--verbose</b> suggestion when an upload fails. (#817 &lt;https://github.com/pypa/twine/issues/817&gt;)</li>
</ul><h2>TWINE 3.4.2 (2021-07-20)</h2> <h3>Bugfixes</h3> <ul> <li>Improve error message for unsupported metadata. (#755 &lt;https://github.com/pypa/twine/issues/755&gt;)</li> <li>Improve error message for a missing config file. (#770 &lt;https://github.com/pypa/twine/issues/770&gt;)</li> <li>Do not include md5_digest or blake2_256_digest if FIPS mode is enabled on the host. This removes those fields from the metadata before sending the metadata to the repository. (#776 &lt;https://github.com/pypa/twine/issues/776&gt;)</li>
</ul><h2>TWINE 3.4.1 (2021-03-16)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix a regression that was causing some namespace packages with dots in them fail to upload to PyPI. (#745 &lt;https://github.com/pypa/twine/issues/745&gt;)</dd>
</dl><h2>TWINE 3.4.0 (2021-03-15)</h2> <h3>Features</h3> <ul> <li>Prefer importlib.metadata for entry point handling. (#728 &lt;https://github.com/pypa/twine/issues/728&gt;)</li> <li>Rely on importlib_metadata 3.6 for nicer entry point processing. (#732 &lt;https://github.com/pypa/twine/issues/732&gt;)</li> <li>Eliminate dependency on setuptools/pkg_resources and replace with packaging and importlib_metadata. (#736 &lt;https://github.com/pypa/twine/issues/736&gt;)</li>
</ul><h2>TWINE 3.3.0 (2020-12-23)</h2> <h3>Features</h3> <ul> <li>Print files to be uploaded using <b>upload --verbose</b> (#670 &lt;https://github.com/pypa/twine/issues/670&gt;)</li> <li>Print configuration file location when using <b>upload --verbose</b> (#675 &lt;https://github.com/pypa/twine/issues/675&gt;)</li> <li>Print source and values of credentials when using <b>upload --verbose</b> (#685 &lt;https://github.com/pypa/twine/issues/685&gt;)</li> <li>Add support for Python 3.9 (#708 &lt;https://github.com/pypa/twine/issues/708&gt;)</li> <li>Turn warnings into errors when using <b>check --strict</b> (#715 &lt;https://github.com/pypa/twine/issues/715&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Make password optional when using <b>upload --client-cert</b> (#678 &lt;https://github.com/pypa/twine/issues/678&gt;)</li> <li>Support more Nexus versions with <b>upload --skip-existing</b> (#693 &lt;https://github.com/pypa/twine/issues/693&gt;)</li> <li>Support Gitlab Enterprise with <b>upload --skip-existing</b> (#698 &lt;https://github.com/pypa/twine/issues/698&gt;)</li> <li>Show a better error message for malformed files (#714 &lt;https://github.com/pypa/twine/issues/714&gt;)</li>
</ul><h3>Improved Documentation</h3> <ul> <li>Adopt PSF code of conduct (#680 &lt;https://github.com/pypa/twine/issues/680&gt;)</li> <li>Adopt towncrier for the changleog (#718 &lt;https://github.com/pypa/twine/issues/718&gt;)</li>
</ul><h2>TWINE 3.2.0 (2020-06-24)</h2> <h3>Features</h3> <ul> <li>Improve display of HTTP errors during upload (#666 &lt;https://github.com/pypa/twine/issues/666&gt;)</li> <li>Print packages and signatures to be uploaded when using <b>--verbose</b> option (#652 &lt;https://github.com/pypa/twine/issues/652&gt;)</li> <li>Use red text when printing errors on the command line (#649 &lt;https://github.com/pypa/twine/issues/649&gt;)</li> <li>Require repository URL scheme to be <b>http</b> or <b>https</b> (#602 &lt;https://github.com/pypa/twine/issues/602&gt;)</li> <li>Add type annotations, checked with mypy, with <b>PEP 561</b> &lt;https://peps.python.org/pep-0561/&gt; support for users of Twine's API (#231 &lt;https://github.com/pypa/twine/issues/231&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Update URL to <b>.pypirc</b> specification (#655 &lt;https://github.com/pypa/twine/issues/655&gt;)</li> <li>Don't raise an exception when Python version can't be parsed from filename (#612 &lt;https://github.com/pypa/twine/issues/612&gt;)</li> <li>Fix inaccurate retry message during <b>upload</b> (#611 &lt;https://github.com/pypa/twine/issues/611&gt;)</li> <li>Clarify error messages for archive format (#601 &lt;https://github.com/pypa/twine/issues/601&gt;)</li>
</ul><h2>TWINE 3.1.1 (2019-11-27)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Restore <b>--non-interactive</b> as a flag not expecting an argument. (#548 &lt;https://github.com/pypa/twine/issues/548&gt;)</dd>
</dl><h2>TWINE 3.1.0 (2019-11-23)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Add support for specifying <b>--non-interactive</b> as an environment variable. (#547 &lt;https://github.com/pypa/twine/issues/547&gt;)</dd>
</dl><h2>TWINE 3.0.0 (2019-11-18)</h2> <h3>Features</h3> <ul> <li>When a client certificate is indicated, all password processing is disabled. (#336 &lt;https://github.com/pypa/twine/issues/336&gt;)</li> <li>Add <b>--non-interactive</b> flag to abort upload rather than interactively prompt if credentials are missing. (#489 &lt;https://github.com/pypa/twine/issues/489&gt;)</li> <li>Twine now unconditionally requires the keyring library and no longer supports uninstalling <b>keyring</b> as a means to disable that functionality. Instead, use <b>keyring --disable</b> keyring functionality if necessary. (#524 &lt;https://github.com/pypa/twine/issues/524&gt;)</li> <li>Add Python 3.8 to classifiers. (#518 &lt;https://github.com/pypa/twine/issues/518&gt;)</li>
</ul><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>More robust handling of server response in <b>--skip-existing</b> (#332 &lt;https://github.com/pypa/twine/issues/332&gt;)</dd>
</dl><h2>TWINE 2.0.0 (2019-09-24)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Twine now requires Python 3.6 or later. Use pip 9 or pin to &quot;twine&lt;2&quot; to install twine on older Python versions. (#437 &lt;https://github.com/pypa/twine/issues/437&gt;)</dd>
</dl><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Require requests 2.20 or later to avoid reported security vulnerabilities in earlier releases. (#491 &lt;https://github.com/pypa/twine/issues/491&gt;)</dd>
</dl><h2>TWINE 1.15.0 (2019-09-17)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Improved output on <b>check</b> command: Prints a message when there are no distributions given to check. Improved handling of errors in a distribution's markup, avoiding messages flowing through to the next distribution's errors. (#488 &lt;https://github.com/pypa/twine/issues/488&gt;)</dd>
</dl><h2>TWINE 1.14.0 (2019-09-06)</h2> <h3>Features</h3> <ul> <li>Show Warehouse URL after uploading a package (#459 &lt;https://github.com/pypa/twine/issues/459&gt;)</li> <li>Better error handling and gpg2 fallback if gpg not available. (#456 &lt;https://github.com/pypa/twine/issues/456&gt;)</li> <li>Now provide a more meaningful error on redirect during upload. (#310 &lt;https://github.com/pypa/twine/issues/310&gt;)</li>
</ul><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fail more gracefully when encountering bad metadata (#341 &lt;https://github.com/pypa/twine/issues/341&gt;)</dd>
</dl><h2>TWINE 1.13.0 (2019-02-13)</h2> <h3>Features</h3> <ul> <li>Add disable_progress_bar option to disable tqdm. (#427 &lt;https://github.com/pypa/twine/issues/427&gt;)</li> <li>Allow defining an empty username and password in .pypirc. (#426 &lt;https://github.com/pypa/twine/issues/426&gt;)</li> <li>Support keyring.get_credential. (#419 &lt;https://github.com/pypa/twine/issues/419&gt;)</li> <li>Support keyring.get_username_and_password. (#418 &lt;https://github.com/pypa/twine/issues/418&gt;)</li> <li>Add Python 3.7 to classifiers. (#416 &lt;https://github.com/pypa/twine/issues/416&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Restore prompts while retaining support for suppressing prompts. (#452 &lt;https://github.com/pypa/twine/issues/452&gt;)</li> <li>Avoid requests-toolbelt to 0.9.0 to prevent attempting to use openssl when it isn't available. (#447 &lt;https://github.com/pypa/twine/issues/447&gt;)</li> <li>Use io.StringIO instead of StringIO. (#444 &lt;https://github.com/pypa/twine/issues/444&gt;)</li> <li>Only install pyblake2 if needed. (#441 &lt;https://github.com/pypa/twine/issues/441&gt;)</li> <li>Use modern Python language features. (#436 &lt;https://github.com/pypa/twine/issues/436&gt;)</li> <li>Specify python_requires in setup.py (#435 &lt;https://github.com/pypa/twine/issues/435&gt;)</li> <li>Use https URLs everywhere. (#432 &lt;https://github.com/pypa/twine/issues/432&gt;)</li> <li>Fix --skip-existing for Nexus Repos. (#428 &lt;https://github.com/pypa/twine/issues/428&gt;)</li> <li>Remove unnecessary usage of readme_render.markdown. (#421 &lt;https://github.com/pypa/twine/issues/421&gt;)</li> <li>Don't crash if there's no package description. (#412 &lt;https://github.com/pypa/twine/issues/412&gt;)</li> <li>Fix keyring support. (#408 &lt;https://github.com/pypa/twine/issues/408&gt;)</li>
</ul><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>Refactor tox env and travis config. (#439 &lt;https://github.com/pypa/twine/issues/439&gt;)</dd>
</dl><h2>TWINE 1.12.1 (2018-09-24)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix regression with upload exit code (#404 &lt;https://github.com/pypa/twine/issues/404&gt;)</dd>
</dl><h2>TWINE 1.12.0 (2018-09-24)</h2> <h3>Features</h3> <ul> <li>Add <b>twine check</b> command to check long description (#395 &lt;https://github.com/pypa/twine/issues/395&gt;)</li> <li>Drop support for Python 3.3 (#392 &lt;https://github.com/pypa/twine/issues/392&gt;)</li> <li>Empower <b>--skip-existing</b> for Artifactory repositories (#363 &lt;https://github.com/pypa/twine/issues/363&gt;)</li>
</ul><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Avoid MD5 when Python is compiled in FIPS mode (#367 &lt;https://github.com/pypa/twine/issues/367&gt;)</dd>
</dl><h2>TWINE 1.11.0 (2018-03-19)</h2> <h3>Features</h3> <ul> <li>Remove PyPI as default <b>register</b> package index. (#320 &lt;https://github.com/pypa/twine/issues/320&gt;)</li> <li>Support Metadata 2.1 (<b>PEP 566</b> &lt;https://peps.python.org/pep-0566/&gt;), including Markdown for <b>description</b> fields. (#319 &lt;https://github.com/pypa/twine/issues/319&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Raise exception if attempting upload to deprecated legacy PyPI URLs. (#322 &lt;https://github.com/pypa/twine/issues/322&gt;)</li> <li>Avoid uploading to PyPI when given alternate repository URL, and require <b>http://</b> or <b>https://</b> in <b>repository_url</b>. (#269 &lt;https://github.com/pypa/twine/issues/269&gt;)</li>
</ul><h3>Misc</h3> <ul> <li>Update PyPI URLs &lt;https://packaging.python.org/guides/migrating-to-pypi-org/&gt;. (#318 &lt;https://github.com/pypa/twine/issues/318&gt;)</li> <li>Add new maintainer, release checklists. (#314 &lt;https://github.com/pypa/twine/issues/314&gt;)</li> <li>Add instructions on how to use keyring. (#277 &lt;https://github.com/pypa/twine/issues/277&gt;)</li>
</ul><h2>TWINE 1.10.0 (2018-03-07)</h2> <h3>Features</h3> <ul> <li>Link to changelog from <b>README</b> (#46 &lt;https://github.com/pypa/twine/issues/46&gt;)</li> <li>Reorganize &amp; improve user &amp; developer documentation. (#304 &lt;https://github.com/pypa/twine/issues/304&gt;)</li> <li>Revise docs predicting future of <b>twine</b> (#303 &lt;https://github.com/pypa/twine/issues/303&gt;)</li> <li>Add architecture overview to docs (#296 &lt;https://github.com/pypa/twine/issues/296&gt;)</li> <li>Add doc building instructions (#295 &lt;https://github.com/pypa/twine/issues/295&gt;)</li> <li>Declare support for Python 3.6 (#257 &lt;https://github.com/pypa/twine/issues/257&gt;)</li> <li>Improve progressbar (#256 &lt;https://github.com/pypa/twine/issues/256&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Degrade gracefully when keyring is unavailable (#315 &lt;https://github.com/pypa/twine/issues/315&gt;)</li> <li>Fix changelog formatting (#299 &lt;https://github.com/pypa/twine/issues/299&gt;)</li> <li>Fix syntax highlighting in <b>README</b> (#298 &lt;https://github.com/pypa/twine/issues/298&gt;)</li> <li>Fix Read the Docs, tox, Travis configuration (#297 &lt;https://github.com/pypa/twine/issues/297&gt;)</li> <li>Fix Travis CI and test configuration (#286 &lt;https://github.com/pypa/twine/issues/286&gt;)</li> <li>Print progress to <b>stdout</b>, not <b>stderr</b> (#268 &lt;https://github.com/pypa/twine/issues/268&gt;)</li> <li>Fix <b>--repository[-url]</b> help text (#265 &lt;https://github.com/pypa/twine/issues/265&gt;)</li> <li>Remove obsolete registration guidance (#200 &lt;https://github.com/pypa/twine/issues/200&gt;)</li>
</ul><h2>TWINE 1.9.1 (2017-05-27)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Blacklist known bad versions of Requests. (#253 &lt;https://github.com/pypa/twine/issues/253&gt;)</dd>
</dl><h2>TWINE 1.9.0 (2017-05-22)</h2> <h3>Bugfixes</h3> <ul> <li>Twine sends less information about the user's system in the User-Agent string. (#229 &lt;https://github.com/pypa/twine/issues/229&gt;)</li> <li>Fix <b>--skip-existing</b> when used to upload a package for the first time. (#220 &lt;https://github.com/pypa/twine/issues/220&gt;)</li> <li>Fix precedence of <b>--repository-url</b> over <b>--repository</b>. (#206 &lt;https://github.com/pypa/twine/issues/206&gt;)</li>
</ul><h3>Misc</h3> <ul> <li>Twine will now resolve passwords using the keyring &lt;https://pypi.org/project/keyring/&gt; if available. Module can be required with the <b>keyring</b> extra.</li> <li>Twine will use <b>hashlib.blake2b</b> on Python 3.6+ instead of pyblake2</li>
</ul><h2>TWINE 1.8.1 (2016-08-09)</h2> <h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>Check if a package exists if the URL is one of:</dd>
</dl> <ul> <li><b>https://pypi.python.org/pypi/</b></li> <li><b>https://upload.pypi.org/</b></li> <li><b>https://upload.pypi.io/</b></li>
</ul>
<p>This helps people with <b>https://upload.pypi.io</b> still in their <b>.pypirc</b> file.</p>
<h2>TWINE 1.8.0 (2016-08-08)</h2> <h3>Features</h3> <ul> <li>Switch from upload.pypi.io to upload.pypi.org. (#201 &lt;https://github.com/pypa/twine/issues/201&gt;)</li> <li>Retrieve configuration from the environment as a default. (#144 &lt;https://github.com/pypa/twine/issues/144&gt;)</li>
</ul> <ul> <li>Repository URL will default to <b>TWINE_REPOSITORY</b></li> <li>Username will default to <b>TWINE_USERNAME</b></li> <li>Password will default to <b>TWINE_PASSWORD</b></li>
</ul>
<ul> <li>Allow the Repository URL to be provided on the command-line (<b>--repository-url</b>) or via an environment variable (<b>TWINE_REPOSITORY_URL</b>). (#166 &lt;https://github.com/pypa/twine/issues/166&gt;)</li> <li>Generate Blake2b 256 digests for packages <i>if</i> <b>pyblake2</b> is installed. Users can use <b>python -m pip install twine[with-blake2]</b> to have <b>pyblake2</b> installed with Twine. (#171 &lt;https://github.com/pypa/twine/issues/171&gt;)</li>
</ul><h3>Misc</h3> <ul> <li>Generate SHA256 digest for all packages by default.</li> <li>Stop testing on Python 2.6.</li> <li>Warn users if they receive a 500 error when uploading to <b>*pypi.python.org</b> (#199 &lt;https://github.com/pypa/twine/issues/199&gt;)</li>
</ul><h2>TWINE 1.7.4 (2016-07-09)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Correct a packaging error.</dd>
</dl><h2>TWINE 1.7.3 (2016-07-08)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix uploads to instances of pypiserver using <b>--skip-existing</b>. We were not properly checking the return status code on the response after attempting an upload. (#195 &lt;https://github.com/pypa/twine/issues/195&gt;)</dd>
</dl><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>Avoid attempts to upload a package if we can find it on Legacy PyPI.</dd>
</dl><h2>TWINE 1.7.2 (2016-07-05)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix issue where we were checking the existence of packages even if the user didn't specify <b>--skip-existing</b>. (#189 &lt;https://github.com/pypa/twine/issues/189&gt;) (#191 &lt;https://github.com/pypa/twine/issues/191&gt;)</dd>
</dl><h2>TWINE 1.7.1 (2016-07-05)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Clint was not specified in the wheel metadata as a dependency. (#187 &lt;https://github.com/pypa/twine/issues/187&gt;)</dd>
</dl><h2>TWINE 1.7.0 (2016-07-04)</h2> <h3>Features</h3> <ul> <li>Support <b>--cert</b> and <b>--client-cert</b> command-line flags and config file options for feature parity with pip. This allows users to verify connections to servers other than PyPI (e.g., local package repositories) with different certificates. (#142 &lt;https://github.com/pypa/twine/issues/142&gt;)</li> <li>Add progress bar to uploads. (#152 &lt;https://github.com/pypa/twine/issues/152&gt;)</li> <li>Allow <b>--skip-existing</b> to work for 409 status codes. (#162 &lt;https://github.com/pypa/twine/issues/162&gt;)</li> <li>Implement retries when the CDN in front of PyPI gives us a 5xx error. (#167 &lt;https://github.com/pypa/twine/issues/167&gt;)</li> <li>Switch Twine to upload to pypi.io instead of pypi.python.org. (#177 &lt;https://github.com/pypa/twine/issues/177&gt;)</li>
</ul><h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Allow passwords to have <b>%</b>s in them. (#186 &lt;https://github.com/pypa/twine/issues/186&gt;)</dd>
</dl><h2>TWINE 1.6.5 (2015-12-16)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Bump requests-toolbelt version to ensure we avoid ConnectionErrors (#155 &lt;https://github.com/pypa/twine/issues/155&gt;)</dd>
</dl><h2>TWINE 1.6.4 (2015-10-27)</h2> <h3>Bugfixes</h3> <ul> <li>Paths with hyphens in them break the Wheel regular expression. (#145 &lt;https://github.com/pypa/twine/issues/145&gt;)</li> <li>Exception while accessing the <b>repository</b> key (sic) when raising a redirect exception. (#146 &lt;https://github.com/pypa/twine/issues/146&gt;)</li>
</ul><h2>TWINE 1.6.3 (2015-10-05)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix uploading signatures causing a 500 error after large file support was added. (#137 &lt;https://github.com/pypa/twine/issues/137&gt;, #140 &lt;https://github.com/pypa/twine/issues/140&gt;)</dd>
</dl><h2>TWINE 1.6.2 (2015-09-28)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Upload signatures with packages appropriately (#132 &lt;https://github.com/pypa/twine/issues/132&gt;)</dd>
</dl> <p>As part of the refactor for the 1.6.0 release, we were using the wrong name to find the signature file.</p><p>This also uncovered a bug where if you're using twine in a situation where <b>*</b> is not expanded by your shell, we might also miss uploading signatures to PyPI. Both were fixed as part of this.</p>
<h2>TWINE 1.6.1 (2015-09-18)</h2> <h3>Bugfixes</h3> <dl> 
<dt>•</dt> 
<dd>Fix signing support for uploads (#130 &lt;https://github.com/pypa/twine/issues/130&gt;)</dd>
</dl><h2>TWINE 1.6.0 (2015-09-14)</h2> <h3>Features</h3> <ul> <li>Allow the user to specify the location of their <b>.pypirc</b> (#97 &lt;https://github.com/pypa/twine/issues/97&gt;)</li> <li>Support registering new packages with <b>twine register</b> (#8 &lt;https://github.com/pypa/twine/issues/8&gt;)</li> <li>Add the <b>--skip-existing</b> flag to <b>twine upload</b> to allow users to skip releases that already exist on PyPI. (#115 &lt;https://github.com/pypa/twine/issues/115&gt;)</li> <li>Upload wheels first to PyPI (#106 &lt;https://github.com/pypa/twine/issues/106&gt;)</li> <li>Large file support via the <b>requests-toolbelt</b> (#104 &lt;https://github.com/pypa/twine/issues/104&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Raise an exception on redirects (#92 &lt;https://github.com/pypa/twine/issues/92&gt;)</li> <li>Work around problems with Windows when using <b>getpass.getpass</b> (#116 &lt;https://github.com/pypa/twine/issues/116&gt;)</li> <li>Warnings triggered by pkginfo searching for <b>PKG-INFO</b> files should no longer be user visible. (#114 &lt;https://github.com/pypa/twine/issues/114&gt;)</li> <li>Provide more helpful messages if <b>.pypirc</b> is out of date. (#111 &lt;https://github.com/pypa/twine/issues/111&gt;)</li>
</ul><h2>TWINE 1.5.0 (2015-03-10)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Support commands not named &quot;gpg&quot; for signing (#29 &lt;https://github.com/pypa/twine/issues/29&gt;)</dd>
</dl><h3>Bugfixes</h3> <ul> <li>Display information about the version of setuptools installed (#85 &lt;https://github.com/pypa/twine/issues/85&gt;)</li> <li>Support deprecated pypirc file format (#61 &lt;https://github.com/pypa/twine/issues/61&gt;)</li>
</ul><h3>Misc</h3> <dl> 
<dt>•</dt> 
<dd>Add lower-limit to requests dependency</dd>
</dl><h2>TWINE 1.4.0 (2014-12-12)</h2> <h3>Features</h3> <ul> <li>Switch to a git style dispatching for the commands to enable simpler commands and programmatic invocation. (#6 &lt;https://github.com/pypa/twine/issues/6&gt;)</li> <li>Parse <b>~/.pypirc</b> ourselves and use <b>subprocess</b> instead of the <b>distutils.spawn</b> module. (#13 &lt;https://github.com/pypa/twine/issues/13&gt;)</li>
</ul><h3>Bugfixes</h3> <ul> <li>Expand globs and check for existence of dists to upload (#65 &lt;https://github.com/pypa/twine/issues/65&gt;)</li> <li>Fix issue uploading packages with <b>_</b>s in the name (#47 &lt;https://github.com/pypa/twine/issues/47&gt;)</li> <li>List registered commands in help text (#34 &lt;https://github.com/pypa/twine/issues/34&gt;)</li> <li>Use <b>pkg_resources</b> to load registered commands (#32 &lt;https://github.com/pypa/twine/issues/32&gt;)</li> <li>Prevent ResourceWarning from being shown (#28 &lt;https://github.com/pypa/twine/issues/28&gt;)</li> <li>Add support for uploading Windows installers (#26 &lt;https://github.com/pypa/twine/issues/26&gt;)</li>
</ul><h2>TWINE 1.3.0 (2014-03-31)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Additional functionality.</dd>
</dl><h2>TWINE 1.2.2 (2013-10-03)</h2> <h3>Features</h3> <dl> 
<dt>•</dt> 
<dd>Basic functionality.</dd>
</dl><p>We are happy you have decided to contribute to Twine.</p>
<p>Please see the GitHub repository &lt;https://github.com/pypa/twine&gt; for code and more documentation, and the official Python Packaging User Guide &lt;https://packaging.python.org/tutorials/packaging-projects/&gt; for user documentation. To ask questions or get involved, you can join the Python Packaging Discourse forum &lt;https://discuss.python.org/c/packaging/&gt;, <b>#pypa</b> or <b>#pypa-dev</b> on IRC &lt;https://web.libera.chat/#pypa-dev,#pypa&gt;, or the distutils-sig mailing list &lt;https://mail.python.org/mailman3/lists/distutils-sig.python.org/&gt;.</p>
<p>Everyone interacting in the Twine project's codebases, issue trackers, chat rooms, and mailing lists is expected to follow the PSF Code of Conduct &lt;https://github.com/pypa/.github/blob/main/CODE_OF_CONDUCT.md&gt;.</p> <h2>GETTING STARTED</h2>
<p>We use tox &lt;https://tox.readthedocs.io/&gt; to run tests, check code style, and build the documentation. To install <b>tox</b>, run:</p> 
<pre>python3 -m pip install tox
</pre>
<p>Clone the twine repository from GitHub, then run:</p> 
<pre>cd /path/to/your/local/twine
tox -e dev
</pre>
<p>This creates a virtual environment &lt;https://packaging.python.org/guides/installing-using-pip-and-virtual-environments/&gt;, so that twine and its dependencies do not interfere with other packages installed on your machine. In the virtual environment, <b>twine</b> is pointing at your local copy, so when you make changes, you can easily see their effect.</p>
<p>The virtual environment also contains the tools for running tests and checking code style, so you can run them on single files directly or in your code editor. However, we still encourage using the <b>tox</b> commands below on the whole codebase.</p>
<p>To use the virtual environment, run:</p> 
<pre>source venv/bin/activate
</pre>
<h3>Building the documentation</h3>
<p>Additions and edits to twine's documentation are welcome and appreciated.</p>
<p>To preview the docs while you're making changes, run:</p> 
<pre>tox -e watch-docs
</pre>
<p>Then open a web browser to &lt;http://127.0.0.1:8000&gt;.</p>
<p>When you're done making changes, lint and build the docs locally before making a pull request. In your active virtual environment, run:</p> 
<pre>tox -e docs
</pre>
<p>The HTML of the docs will be written to <b>docs/_build/html</b>.</p> <h3>Code style</h3>
<p>To automatically reformat your changes with isort &lt;https://timothycrosley.github.io/isort/&gt; and black &lt;https://black.readthedocs.io/&gt;, run:</p> 
<pre>tox -e format
</pre>
<p>To detect any remaining code smells with flake8 &lt;https://flake8.pycqa.org/&gt;, run:</p> 
<pre>tox -e lint
</pre>
<p>To perform strict type-checking using mypy &lt;https://mypy.readthedocs.io/&gt;, run:</p> 
<pre>tox -e types
</pre>
<p>Any errors from <b>lint</b> or <b>types</b> need to be fixed manually.</p>
<p>Additionally, we prefer that <b>import</b> statements be used for packages and modules only, rather than individual classes or functions.</p> <h3>Testing</h3>
<p>We use pytest &lt;https://docs.pytest.org/&gt; for writing and running tests.</p>
<p>To run the tests in your virtual environment, run:</p> 
<pre>tox -e py
</pre>
<p>To pass options to <b>pytest</b>, e.g. the name of a test, run:</p> 
<pre>tox -e py -- tests/test_upload.py::test_exception_for_http_status
</pre>
<p>Twine is continuously tested against supported versions of Python using GitHub Actions &lt;https://github.com/pypa/twine/actions&gt;. To run the tests against a specific version, e.g. Python 3.8, you will need it installed on your machine. Then, run:</p> 
<pre>tox -e py38
</pre>
<p>To run the &quot;integration&quot; tests of uploading to real package indexes, run:</p> 
<pre>tox -e integration
</pre>
<p>To run the tests against all supported Python versions, check code style, and build the documentation, run:</p> 
<pre>tox
</pre>
<h2>SUBMITTING CHANGES</h2> <dl> 
<dt>1.</dt> 
<dd>Fork the GitHub repository &lt;https://github.com/pypa/twine&gt;.</dd> 
<dt>2.</dt> 
<dd>Make a branch off of <b>main</b> and commit your changes to it.</dd> 
<dt>3.</dt> 
<dd>Run the tests, check code style, and build the docs as described above.</dd> 
<dt>4.</dt> 
<dd>Optionally, add your name to the end of the <b>AUTHORS</b> file using the format <b>Name &lt;email@domain.com&gt; (url)</b>, where the <b>(url)</b> portion is optional.</dd> 
<dt>5.</dt> 
<dd>Submit a pull request to the <b>main</b> branch on GitHub, referencing an open issue.</dd> 
<dt>6.</dt> 
<dd>Add a changelog entry.</dd>
</dl><h3>Changelog entries</h3>
<p>The <b>docs/changelog.rst</b> file is built by towncrier &lt;https://pypi.org/project/towncrier/&gt; from files in the <b>changelog/</b> directory. To add an entry, create a file in that directory named <b>{number}.{type}.rst</b>, where <b>{number}</b> is the pull request number, and <b>{type}</b> is <b>feature</b>, <b>bugfix</b>, <b>doc</b>, <b>removal</b>, or <b>misc</b>.</p>
<p>For example, if your PR number is 1234 and it's fixing a bug, then you would create <b>changelog/1234.bugfix.rst</b>. PRs can span multiple categories by creating multiple files: if you added a feature and deprecated/removed an old feature in PR #5678, you would create <b>changelog/5678.feature.rst</b> and <b>changelog/5678.removal.rst</b>.</p>
<p>A changelog entry is meant for end users and should only contain details relevant to them. In order to maintain a consistent style, please keep the entry to the point, in sentence case, shorter than 80 characters, and in an imperative tone. An entry should complete the sentence &quot;This change will ...&quot;. If one line is not enough, use a summary line in an imperative tone, followed by a description of the change in one or more paragraphs, each wrapped at 80 characters and separated by blank lines.</p>
<p>You don't need to reference the pull request or issue number in a changelog entry, since towncrier will add a link using the number in the file name, and the pull request should reference an issue number. Similarly, you don't need to add your name to the entry, since that will be associated with the pull request.</p>
<p>Changelog entries are rendered using reStructuredText &lt;https://www.writethedocs.org/guide/writing/reStructuredText/&gt;, but they should only have minimal formatting (such as <b>``monospaced text``</b>).</p> <h2>ARCHITECTURAL OVERVIEW</h2>
<p>Twine is a command-line tool for interacting with PyPI securely over HTTPS. Its three purposes are to be:</p> <dl> 
<dt>1.</dt> 
<dd>A user-facing tool for publishing on pypi.org</dd> 
<dt>2.</dt> 
<dd>A user-facing tool for publishing on other Python package indexes (e.g., <b>devpi</b> instances)</dd> 
<dt>3.</dt> 
<dd>A useful API for other programs (e.g., <b>zest.releaser</b>) to call for publishing on any Python package index</dd>
</dl><p>Currently, twine has two principal functions: uploading new packages and registering new projects &lt;https://packaging.python.org/glossary/#term-Project&gt; (<b>register</b> is no longer supported on PyPI, and is in Twine for use with other package indexes).</p>
<p>Its command line arguments are parsed in <b>twine/cli.py</b>. The code for registering new projects is in <b>twine/commands/register.py</b>, and the code for uploading is in <b>twine/commands/upload.py</b>. The file <b>twine/package.py</b> contains a single class, <b>PackageFile</b>, which hashes the project files and extracts their metadata. The file <b>twine/repository.py</b> contains the <b>Repository</b> class, whose methods control the URL the package is uploaded to (which the user can specify either as a default, in the <b>.pypirc</b> file, or pass on the command line), and the methods that upload the package securely to a URL.</p>
<p>For more details, refer to the source documentation (currently a work in progress &lt;https://github.com/pypa/twine/issues/635&gt;):</p> <h3>twine package</h3>
<p>Top-level module for Twine.</p>
<p>The contents of this package are not a public API. For more details, see &lt;https://github.com/pypa/twine/issues/194&gt; and &lt;https://github.com/pypa/twine/issues/665&gt;.</p> <h3>twine.commands package</h3>
<p>Module containing the logic for the <b>twine</b> sub-commands.</p>
<p>The contents of this package are not a public API. For more details, see &lt;https://github.com/pypa/twine/issues/194&gt; and &lt;https://github.com/pypa/twine/issues/665&gt;.</p> <h3>twine.commands.check module</h3>
<p>Module containing the logic for <b>twine check</b>.</p> <dl> 
<dt><b>class twine.commands.check._WarningStream</b></dt> 

</dl> <dl> 
<dt><b>write(text: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; int &lt;https://docs.python.org/3/builtins/functions.html#int&gt;</b></dt> 
<dd>Write string to file. <p>Returns the number of characters written, which is always equal to the length of the string.</p> </dd>
</dl>
<dl> 
<dt><b>twine.commands.check._parse_content_type(value: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]]</b></dt> 
<dd>Implement logic of deprecated cgi.parse_header(). <p>From &lt;https://docs.python.org/3.11/library/cgi.html#cgi.parse_header&gt;.</p> </dd>
</dl><dl> 
<dt><b>twine.commands.check._check_file(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, render_warning_stream: _WarningStream) -&gt; Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;], bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;]</b></dt> 
<dd>Check given distribution.</dd>
</dl><dl> 
<dt><b>twine.commands.check.check(dists: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;], strict: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False) -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>Check that a distribution will render correctly on PyPI and display the results. <p>This is currently only validates <b>long_description</b>, but more checks could be added.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dists</b> -- The distribution files to check.</li> <li><b>output_stream</b> -- The destination of the resulting output.</li> <li><b>strict</b> -- If <b>True</b>, treat warnings as errors.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if there are rendering errors, otherwise <b>False</b>.</dd>
</dl>
<dl> 
<dt><b>twine.commands.check.main(args: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>Execute the <b>check</b> command.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>args</b> -- The command-line arguments.</dd> 
<dt><b>Returns</b></dt> 
<dd>The exit status of the <b>check</b> command.</dd>
</dl>
<h3>twine.commands.register module</h3>
<p>Module containing the logic for <b>twine register</b>.</p> <dl> 
<dt><b>twine.commands.register.register(register_settings: Settings, package: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Pre-register a package name with a repository before uploading a distribution. <p>Pre-registration is not supported on PyPI, so the <b>register</b> command is only necessary if you are using a different repository that requires it.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>register_settings</b> -- The configured options relating to repository registration.</li> <li><b>package</b> -- The path of the distribution to use for package metadata.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>twine.exceptions.TwineException</b> -- The registration failed due to a configuration error.</li> <li><b>requests.HTTPError</b> &lt;https://requests.readthedocs.io/en/latest/api.html#requests.HTTPError&gt; -- The repository responded with an error.</li>
</ul>
<dl> 
<dt><b>twine.commands.register.main(args: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Execute the <b>register</b> command.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>args</b> -- The command-line arguments.</dd>
</dl>
<h3>twine.commands.upload module</h3>
<p>Module containing the logic for <b>twine upload</b>.</p> <dl> 
<dt><b>twine.commands.upload.skip_upload(response: Response &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Response&gt;, skip_existing: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;, package: PackageFile) -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>Determine if a failed upload is an error or can be safely ignored.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>response</b> -- The response from attempting to upload <b>package</b> to a repository.</li> <li><b>skip_existing</b> -- If <b>True</b>, use the status and content of <b>response</b> to determine if the package already exists on the repository. If so, then a failed upload is safe to ignore.</li> <li><b>package</b> -- The package that was being uploaded.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>True</b> if a failed upload can be safely ignored, otherwise <b>False</b>.</dd>
</dl>
<dl> 
<dt><b>twine.commands.upload._make_package(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, signatures: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;], attestations: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;], upload_settings: Settings) -&gt; PackageFile</b></dt> 
<dd>Create and sign a package, based off of filename, signatures, and settings. <p>Additionally, any supplied attestations are attached to the package when the settings indicate to do so.</p> </dd>
</dl><dl> 
<dt><b>twine.commands.upload.upload(upload_settings: Settings, dists: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Upload one or more distributions to a repository, and display the progress. <p>If a package already exists on the repository, most repositories will return an error response. However, if <b>upload_settings.skip_existing</b> is <b>True</b>, a message will be displayed and any remaining distributions will be uploaded.</p> <p>For known repositories (like PyPI), the web URLs of successfully uploaded packages will be displayed.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>upload_settings</b> -- The configured options related to uploading to a repository.</li> <li><b>dists</b> -- The distribution files to upload to the repository. This can also include <b>.asc</b> and <b>.attestation</b> files, which will be added to their respective file uploads.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>twine.exceptions.TwineException</b> -- The upload failed due to a configuration error.</li> <li><b>requests.HTTPError</b> &lt;https://requests.readthedocs.io/en/latest/api.html#requests.HTTPError&gt; -- The repository responded with an error.</li>
</ul>
<dl> 
<dt><b>twine.commands.upload.main(args: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Execute the <b>upload</b> command.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>args</b> -- The command-line arguments.</dd>
</dl>
<h3>twine.auth module</h3> <dl> 
<dt><b>twine.auth.TOKEN_RENEWAL_THRESHOLD: Final &lt;https://docs.python.org/3/library/typing.html#typing.Final&gt;[timedelta &lt;https://docs.python.org/3/library/datetime.html#datetime.timedelta&gt;] = datetime.timedelta(seconds=300)</b></dt> 
<dd>Tokens expire after 15 minutes, let's start allowing renewal/replacement after 10 minutes that way if we fail, we may still have time to replace it before it expires. Thus, if our current time + this threshold is past the greater or equal to the expiration time, we should start trying to replace the token.</dd>
</dl><dl> 
<dt><b>class twine.auth.CredentialInput</b></dt> 

</dl> <dl> 
<dt><b>__init__(username: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, password: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.auth.TrustedPublishingTokenRetrievalError</b></dt> 

</dl> <dl> 
<dt><b>code: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>description: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.auth.TrustedPublishingToken</b></dt> 

</dl> <dl> 
<dt><b>message: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>errors: list &lt;https://docs.python.org/3/builtins/stdtypes.html#list&gt;[TrustedPublishingTokenRetrievalError] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>token: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>success: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>expires: int &lt;https://docs.python.org/3/builtins/functions.html#int&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.auth.TrustedPublishingAuthenticator</b></dt> 

</dl> <dl> 
<dt><b>__init__(resolver: Resolver) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.auth.Resolver</b></dt> 

</dl> <dl> 
<dt><b>_tp_token: TrustedPublishingToken | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None</b></dt> 

</dl>

<dl> 
<dt><b>_expires: int &lt;https://docs.python.org/3/builtins/functions.html#int&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None</b></dt> 

</dl>

<dl> 
<dt><b>__init__(config: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;], input: CredentialInput) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>property authenticator: AuthBase &lt;https://requests.readthedocs.io/en/latest/api.html#requests.auth.AuthBase&gt;</b></dt> 

</dl>

<dl> 
<dt><b>classmethod choose(interactive: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;) -&gt; Type &lt;https://docs.python.org/3/library/typing.html#typing.Type&gt;[Resolver]</b></dt> 

</dl>

<dl> 
<dt><b>property username: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>property password: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_has_valid_cached_tp_token() -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_make_trusted_publishing_token() -&gt; TrustedPublishingToken | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>make_trusted_publishing_token() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>property system: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>get_username_from_keyring() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>get_password_from_keyring() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>username_from_keyring_or_prompt() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>password_from_keyring_or_trusted_publishing_or_prompt() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>prompt(what: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, how: Callable &lt;https://docs.python.org/3/library/typing.html#typing.Callable&gt;[[...], str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>is_pypi() -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>As of 2024-01-01, PyPI requires API tokens for uploads.</dd>
</dl>
<dl> 
<dt><b>class twine.auth.Private</b></dt> 

</dl> <dl> 
<dt><b>prompt(what: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, how: Callable &lt;https://docs.python.org/3/library/typing.html#typing.Callable&gt;[[...], str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>
<h3>twine.cli module</h3> <dl> 
<dt><b>twine.cli.configure_output() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl><dl> 
<dt><b>twine.cli.list_dependencies_and_versions() -&gt; List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]]</b></dt> 

</dl><dl> 
<dt><b>twine.cli.dep_versions() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl><dl> 
<dt><b>twine.cli.dispatch(argv: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;</b></dt> 

</dl><h3>twine.exceptions module</h3>
<p>Module containing exceptions raised by twine.</p> <dl> 
<dt><b>exception twine.exceptions.TwineException</b></dt> 
<dd>Base class for all exceptions raised by twine.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.RedirectDetected</b></dt> 
<dd>A redirect was detected that the user needs to resolve. <p>In some cases, requests refuses to issue a new POST request after a redirect. In order to prevent a confusing user experience, we raise this exception to allow users to know the index they're uploading to is redirecting them.</p> </dd>
</dl> <dl> 
<dt><b>classmethod from_args(repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, redirect_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; RedirectDetected</b></dt> 

</dl>
<dl> 
<dt><b>exception twine.exceptions.PackageNotFound</b></dt> 
<dd>A package file was provided that could not be found on the file system. <p>This is only used when attempting to register a package_file.</p> </dd>
</dl><dl> 
<dt><b>exception twine.exceptions.UploadToDeprecatedPyPIDetected</b></dt> 
<dd>An upload attempt was detected to deprecated PyPI domains. <p>The sites pypi.python.org and testpypi.python.org are deprecated.</p> </dd>
</dl> <dl> 
<dt><b>classmethod from_args(target_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, default_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, test_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; UploadToDeprecatedPyPIDetected</b></dt> 
<dd>Return an UploadToDeprecatedPyPIDetected instance.</dd>
</dl>
<dl> 
<dt><b>exception twine.exceptions.UnsupportedConfiguration</b></dt> 
<dd>An upload attempt was detected using features not supported by a repository. <p>The features specified either in configuration or on the command-line.</p> </dd>
</dl> <dl> 
<dt><b>class Builder</b></dt> 
<dd>Build the parameters for an UnsupportedConfiguration exception. <p>In the event we add additional features we are not allowing with something other than PyPI or TestPyPI, we can use a builder to accumulate them all instead of requiring someone to run multiple times to discover all unsupported configuration options.</p> </dd>
</dl> <dl> 
<dt><b>__init__() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>features: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>with_repository_url(repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; Builder</b></dt> 

</dl>

<dl> 
<dt><b>with_feature(feature: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; Builder</b></dt> 

</dl>

<dl> 
<dt><b>finalize() -&gt; UnsupportedConfiguration</b></dt> 

</dl>
<dl> 
<dt><b>exception twine.exceptions.UnreachableRepositoryURLDetected</b></dt> 
<dd>An upload attempt was detected to a URL without a protocol prefix. <p>All repository URLs must have a protocol (e.g., <b>https://</b>).</p> </dd>
</dl><dl> 
<dt><b>exception twine.exceptions.InvalidSigningConfiguration</b></dt> 
<dd>Both the sign and identity parameters must be present.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.InvalidSigningExecutable</b></dt> 
<dd>Signing executable must be installed on system.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.InvalidConfiguration</b></dt> 
<dd>Raised when configuration is invalid.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.InvalidDistribution</b></dt> 
<dd>Raised when a distribution is invalid.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.NonInteractive</b></dt> 
<dd>Raised in non-interactive mode when credentials could not be found.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.TrustedPublishingFailure</b></dt> 
<dd>Raised if we expected to use trusted publishing but couldn't.</dd>
</dl><dl> 
<dt><b>exception twine.exceptions.InvalidPyPIUploadURL</b></dt> 
<dd>Repository configuration tries to use PyPI with an incorrect URL. <p>For example, &lt;https://pypi.org&gt; instead of &lt;https://upload.pypi.org/legacy&gt;.</p> </dd>
</dl><h3>twine.package module</h3> <dl> 
<dt><b>twine.package._safe_name(name: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 
<dd>Convert an arbitrary string to a standard distribution name. <p>Any runs of non-alphanumeric/. characters are replaced with a single '-'.</p> <p>Copied from pkg_resources.safe_name for compatibility with warehouse. See &lt;https://github.com/pypa/twine/issues/743&gt;.</p> </dd>
</dl><dl> 
<dt><b>class twine.package.PackageMetadata</b></dt> 

</dl> <dl> 
<dt><b>metadata_version: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>name: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>version: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>platform: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>summary: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>description: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>keywords: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>home_page: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>author: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>author_email: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>license: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>supported_platform: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>download_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>classifiers: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>requires: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>provides: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>obsoletes: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>maintainer: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>maintainer_email: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>requires_dist: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>provides_dist: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>obsoletes_dist: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>requires_python: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>requires_external: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>project_urls: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>description_content_type: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>provides_extra: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>dynamic: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>license_expression: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>license_file: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>comment: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>pyversion: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>filetype: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>gpg_signature: Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, bytes &lt;https://docs.python.org/3/builtins/stdtypes.html#bytes&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>attestations: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>sha256_digest: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>blake2_256_digest: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.package.PackageFile</b></dt> 

</dl> <dl> 
<dt><b>__init__(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, comment: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, metadata: RawMetadata, python_version: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, filetype: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>version: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>gpg_signature: Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, bytes &lt;https://docs.python.org/3/builtins/stdtypes.html#bytes&gt;] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>attestations: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>classmethod from_filename(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, comment: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; PackageFile</b></dt> 

</dl>

<dl> 
<dt><b>metadata_dictionary() -&gt; PackageMetadata</b></dt> 
<dd>Merge multiple sources of metadata into a single dictionary. <p>Includes values from filename, PKG-INFO, hashers, and signature.</p> </dd>
</dl>

<dl> 
<dt><b>add_attestations(attestations: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>add_gpg_signature(signature_filepath: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, signature_filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>sign(sign_with: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, identity: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>classmethod run_gpg(gpg_args: Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, ...]) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.package.Hexdigest</b></dt> 
<dd>Hexdigest(sha2, blake2)</dd>
</dl> <dl> 
<dt><b>sha2: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>blake2: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>static __new__(_cls, sha2: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, blake2: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;)</b></dt> 
<dd>Create new instance of Hexdigest(sha2, blake2)</dd>
</dl>

<dl> 
<dt><b>_asdict()</b></dt> 
<dd>Return a new dict which maps field names to their values.</dd>
</dl>

<dl> 
<dt><b>_field_defaults = {}</b></dt> 

</dl>

<dl> 
<dt><b>_fields = ('sha2', 'blake2')</b></dt> 

</dl>

<dl> 
<dt><b>classmethod _make(iterable)</b></dt> 
<dd>Make a new Hexdigest object from a sequence or iterable</dd>
</dl>

<dl> 
<dt><b>_replace(**kwds)</b></dt> 
<dd>Return a new Hexdigest object replacing specified fields with new values</dd>
</dl>
<dl> 
<dt><b>class twine.package.HashManager</b></dt> 
<dd>Manage our hashing objects for simplicity. <p>This will also allow us to better test this logic.</p> </dd>
</dl> <dl> 
<dt><b>__init__(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Initialize our manager and hasher objects.</dd>
</dl>

<dl> 
<dt><b>_sha2_update(content: bytes &lt;https://docs.python.org/3/builtins/stdtypes.html#bytes&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_sha2_hexdigest() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_blake_update(content: bytes &lt;https://docs.python.org/3/builtins/stdtypes.html#bytes&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_blake_hexdigest() -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>hash() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Hash the file contents.</dd>
</dl>

<dl> 
<dt><b>hexdigest() -&gt; Hexdigest</b></dt> 
<dd>Return the hexdigest for the file.</dd>
</dl>
<h3>twine.repository module</h3> <dl> 
<dt><b>class twine.repository.Repository</b></dt> 

</dl> <dl> 
<dt><b>__init__(repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, username: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, password: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, disable_progress_bar: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>close() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>static _convert_metadata_to_list_of_tuples(data: PackageMetadata) -&gt; List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[Tuple &lt;https://docs.python.org/3/library/typing.html#typing.Tuple&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;]]</b></dt> 

</dl>

<dl> 
<dt><b>set_certificate_authority(cacert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>set_client_certificate(clientcert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>register(package: PackageFile) -&gt; Response &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Response&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_upload(package: PackageFile) -&gt; Response &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Response&gt;</b></dt> 

</dl>

<dl> 
<dt><b>upload(package: PackageFile, max_redirects: int &lt;https://docs.python.org/3/builtins/functions.html#int&gt; = 5) -&gt; Response &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Response&gt;</b></dt> 

</dl>

<dl> 
<dt><b>package_is_uploaded(package: PackageFile, bypass_cache: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False) -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>Determine if a package has been uploaded to PyPI already. <p><b>Warning:</b></p> </dd>
</dl> <p>This does not support indexes other than PyPI or TestPyPI</p>
<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>package</b> (<b>PackageFile</b>) -- The package file that will otherwise be uploaded.</li> <li><b>bypass_cache</b> (<i>bool</i> &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;) -- Force a request to PyPI.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True if package has already been uploaded, False otherwise</dd> 
<dt><b>Return type</b></dt> 
<dd>bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</dd>
</dl>

<dl> 
<dt><b>release_urls(packages: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[PackageFile]) -&gt; Set &lt;https://docs.python.org/3/library/typing.html#typing.Set&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]</b></dt> 

</dl>

<dl> 
<dt><b>verify_package_integrity(package: PackageFile) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<h3>twine.settings module</h3>
<p>Module containing logic for handling settings.</p> <dl> 
<dt><b>class twine.settings.Settings</b></dt> 
<dd>Object that manages the configuration for Twine. <p>This object can only be instantiated with keyword arguments.</p> <p>For example,</p> </dd>
</dl> 
<pre>Settings(True, username='fakeusername')
</pre>
<p>Will raise a <b>TypeError</b> &lt;https://docs.python.org/3/builtins/exceptions.html#TypeError&gt;. Instead, you would want</p> 
<pre>Settings(sign=True, username='fakeusername')
</pre>

<dl> 
<dt><b>__init__(*, attestations: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, sign: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, sign_with: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; = 'gpg', identity: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, username: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, password: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, non_interactive: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, comment: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, config_file: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; = utils.DEFAULT_CONFIG_FILE, skip_existing: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, cacert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, client_cert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, repository_name: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; = 'pypi', repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, verbose: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, disable_progress_bar: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = False, **ignored_kwargs: Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Initialize our settings instance.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>attestations</b> -- Whether the package file should be uploaded with attestations.</li> <li><b>sign</b> -- Configure whether the package file should be signed.</li> <li><b>sign_with</b> -- The name of the executable used to sign the package with.</li> <li><b>identity</b> -- The GPG identity that should be used to sign the package file.</li> <li><b>username</b> -- The username used to authenticate to the repository (package index).</li> <li><b>password</b> -- The password used to authenticate to the repository (package index).</li> <li><b>non_interactive</b> -- Do not interactively prompt for username/password if the required credentials are missing.</li> <li><b>comment</b> -- The comment to include with each distribution file.</li> <li><b>config_file</b> -- The path to the configuration file to use.</li> <li><b>skip_existing</b> -- Specify whether twine should continue uploading files if one of them already exists. This primarily supports PyPI. Other package indexes may not be supported.</li> <li><b>cacert</b> -- The path to the bundle of certificates used to verify the TLS connection to the package index.</li> <li><b>client_cert</b> -- The path to the client certificate used to perform authentication to the index. This must be a single file that contains both the private key and the PEM-encoded certificate.</li> <li><b>repository_name</b> -- The name of the repository (package index) to interact with. This should correspond to a section in the config file.</li> <li><b>repository_url</b> -- The URL of the repository (package index) to interact with. This will override the settings inferred from <b>repository_name</b>.</li> <li><b>verbose</b> -- Show verbose output.</li> <li><b>disable_progress_bar</b> -- Disable the progress bar.</li>
</ul>

<dl> 
<dt><b>property username: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>property password: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_allow_noninteractive() -&gt; AbstractContextManager &lt;https://docs.python.org/3/library/contextlib.html#contextlib.AbstractContextManager&gt;[None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;]</b></dt> 
<dd>Bypass NonInteractive error when client cert is present.</dd>
</dl>

<dl> 
<dt><b>property verbose: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 

</dl>

<dl> 
<dt><b>static register_argparse_arguments(parser: ArgumentParser &lt;https://docs.python.org/3/library/argparse.html#argparse.ArgumentParser&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Register the arguments for argparse.</dd>
</dl>

<dl> 
<dt><b>classmethod from_argparse(args: Namespace &lt;https://docs.python.org/3/library/argparse.html#argparse.Namespace&gt;) -&gt; Settings</b></dt> 
<dd>Generate the Settings from parsed arguments.</dd>
</dl>

<dl> 
<dt><b>_handle_package_signing(sign: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;, sign_with: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, identity: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_handle_repository_options(repository_name: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>_handle_certificates(cacert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, client_cert: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>verify_feature_capability() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Verify configured settings are supported for the configured repository. <p>This presently checks: - <b>--skip-existing</b> was only provided for PyPI and TestPyPI</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>twine.exceptions.UnsupportedConfiguration</b> -- The configured features are not available with the configured repository.</dd>
</dl>

<dl> 
<dt><b>check_repository_url() -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Verify we are not using legacy PyPI.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>twine.exceptions.UploadToDeprecatedPyPIDetected</b> -- The configured repository URL is for legacy PyPI.</dd>
</dl>

<dl> 
<dt><b>create_repository() -&gt; Repository</b></dt> 
<dd>Create a new repository for uploading.</dd>
</dl>
<h3>twine.utils module</h3> <dl> 
<dt><b>twine.utils.get_config(path: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;]]</b></dt> 
<dd>Read repository configuration from a file (i.e. ~/.pypirc). <p>Format: &lt;https://packaging.python.org/specifications/pypirc/&gt;</p> <p>If the default config file doesn't exist, return a default configuration for pypyi and testpypi.</p> </dd>
</dl><dl> 
<dt><b>twine.utils.sanitize_url(url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 
<dd>Sanitize a URL. <p>Sanitize URLs, removing any user:password combinations and replacing them with asterisks. Returns the original URL if the string is a non-matching pattern.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>url</b> -- str containing a URL to sanitize.</dd>
</dl>

<dl> 
<dt><b>return:</b></dt> 
<dd>str either sanitized or as entered depending on pattern match.</dd>
</dl>
<dl> 
<dt><b>twine.utils._validate_repository_url(repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Validate the given url for allowed schemes and components.</dd>
</dl><dl> 
<dt><b>twine.utils.get_repository_from_config(config_file: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, repository: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, repository_url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;]</b></dt> 
<dd>Get repository config command-line values or the .pypirc file.</dd>
</dl><dl> 
<dt><b>twine.utils._config_from_repository_url(url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;]</b></dt> 

</dl><dl> 
<dt><b>twine.utils.normalize_repository_url(url: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl><dl> 
<dt><b>twine.utils.get_file_size(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 
<dd>Return the size of a file in KB, or MB if &gt;= 1024 KB.</dd>
</dl><dl> 
<dt><b>twine.utils.check_status_code(response: Response &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Response&gt;, verbose: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Generate a helpful message based on the response from the repository. <p>Raise a custom exception for recognized errors. Otherwise, print the response content (based on the verbose option) before re-raising the HTTPError.</p> </dd>
</dl><dl> 
<dt><b>twine.utils.get_userpass_value(cli_value: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, config: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;], key: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, prompt_strategy: Callable &lt;https://docs.python.org/3/library/typing.html#typing.Callable&gt;[[], str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Get a credential (e.g. a username or password) from the configuration. <p>Uses the following rules:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If <b>cli_value</b> is specified, use that.</dd> 
<dt>2.</dt> 
<dd>If <b>config[key]</b> is specified, use that.</dd> 
<dt>3.</dt> 
<dd>If <b>prompt_strategy</b> is specified, use its return value.</dd> 
<dt>4.</dt> 
<dd>Otherwise return <b>None</b></dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>cli_value</b> -- The value supplied from the command line.</li> <li><b>config</b> -- A dictionary of repository configuration values.</li> <li><b>key</b> -- The credential to look up in <b>config</b>, e.g. <b>&quot;username&quot;</b> or <b>&quot;password&quot;</b>.</li> <li><b>prompt_strategy</b> -- An argumentless function to get the value, e.g. from keyring or by prompting the user.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>The credential value, i.e. the username or password.</dd>
</dl>
<dl> 
<dt><b>twine.utils.get_cacert(cli_value: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, config: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;], *, key: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; = 'ca_cert', prompt_strategy: Callable &lt;https://docs.python.org/3/library/typing.html#typing.Callable&gt;[[], str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Get the CA bundle via <b>get_userpass_value()</b>.</dd>
</dl><dl> 
<dt><b>twine.utils.get_clientcert(cli_value: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;, config: Dict &lt;https://docs.python.org/3/library/typing.html#typing.Dict&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;], *, key: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; = 'client_cert', prompt_strategy: Callable &lt;https://docs.python.org/3/library/typing.html#typing.Callable&gt;[[], str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;] | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None) -&gt; str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 
<dd>Get the client certificate via <b>get_userpass_value()</b>.</dd>
</dl><dl> 
<dt><b>twine.utils.make_requests_session() -&gt; Session &lt;https://requests.readthedocs.io/en/latest/api.html#requests.Session&gt;</b></dt> 
<dd>Prepare a requests Session with retries &amp; twine's user-agent string.</dd>
</dl><dl> 
<dt><b>class twine.utils.EnvironmentDefault</b></dt> 
<dd>Get values from environment variable.</dd>
</dl> <dl> 
<dt><b>__init__(env: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, required: bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt; = True, default: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt; = None, **kwargs: Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>
<dl> 
<dt><b>class twine.utils.EnvironmentFlag</b></dt> 
<dd>Set boolean flag from environment variable.</dd>
</dl> <dl> 
<dt><b>__init__(env: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;, **kwargs: Any &lt;https://docs.python.org/3/library/typing.html#typing.Any&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>static bool_from_env(val: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt; | None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;) -&gt; bool &lt;https://docs.python.org/3/builtins/functions.html#bool&gt;</b></dt> 
<dd>Allow '0' and 'false' and 'no' to be False.</dd>
</dl>
<h3>twine.wheel module</h3> <dl> 
<dt><b>class twine.wheel.Wheel</b></dt> 

</dl> <dl> 
<dt><b>__init__(filename: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;) -&gt; None &lt;https://docs.python.org/3/builtins/constants.html#None&gt;</b></dt> 

</dl>

<dl> 
<dt><b>property py_version: str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;</b></dt> 

</dl>

<dl> 
<dt><b>static find_candidate_metadata_files(names: List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]) -&gt; List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[List &lt;https://docs.python.org/3/library/typing.html#typing.List&gt;[str &lt;https://docs.python.org/3/builtins/stdtypes.html#str&gt;]]</b></dt> 
<dd>Filter files that may be METADATA files.</dd>
</dl>

<dl> 
<dt><b>read() -&gt; bytes &lt;https://docs.python.org/3/builtins/stdtypes.html#bytes&gt;</b></dt> 

</dl>
<h3>Where Twine gets configuration and credentials</h3>
<p>A user can set the repository URL, username, and/or password via command line, <b>.pypirc</b> files, environment variables, and <b>keyring</b>.</p> <h2>ADDING A MAINTAINER</h2>
<p>A checklist for adding a new maintainer to the project.</p> <dl> 
<dt>1.</dt> 
<dd>Add them as a Member in the GitHub repo settings.</dd> 
<dt>2.</dt> 
<dd>Get them Test PyPI and canon PyPI usernames and add them as a Maintainer on our Test PyPI project &lt;https://test.pypi.org/manage/project/twine/collaboration/&gt; and canon PyPI &lt;https://pypi.org/manage/project/twine/collaboration/&gt;.</dd>
</dl><h2>MAKING A NEW RELEASE</h2>
<p>A checklist for creating, testing, and distributing a new version.</p> <dl> 
<dt>1.</dt> 
<dd>Choose a version number, and create a new branch</dd>
</dl> 
<pre>VERSION=3.4.2
git switch -c release-$VERSION
</pre>
<dl> 
<dt>2.</dt> 
<dd>Update <b>docs/changelog.rst</b></dd>
</dl> 
<pre>tox -e changelog -- --version $VERSION
git commit -am &quot;Update changelog for $VERSION&quot;
</pre>
<dl> 
<dt>3.</dt> 
<dd>Open a pull request for review</dd> 
<dt>4.</dt> 
<dd>Merge the pull request, and ensure the GitHub Actions &lt;https://github.com/pypa/twine/actions&gt; build passes</dd> 
<dt>5.</dt> 
<dd>Create a new git tag for the version</dd>
</dl> 
<pre>git switch main
git pull --ff-only upstream main
git tag -m &quot;Release v$VERSION&quot; $VERSION
</pre>
<dl> 
<dt>6.</dt> 
<dd>Push to start the release, and watch it in GitHub Actions &lt;https://github.com/pypa/twine/actions&gt;</dd>
</dl> 
<pre>git push upstream $VERSION
</pre>
<dl> 
<dt>7.</dt> 
<dd>View the new release on PyPI &lt;https://pypi.org/project/twine/&gt;</dd>
</dl><h2>FUTURE DEVELOPMENT</h2>
<p>See our open issues &lt;https://github.com/pypa/twine/issues&gt;.</p>
<p>In the future, <b>pip</b> and <b>twine</b> may merge into a single tool; see ongoing discussion &lt;https://github.com/pypa/packaging-problems/issues/60&gt;.</p>
<p>Twine is a utility for publishing &lt;https://packaging.python.org/tutorials/packaging-projects/&gt; Python packages to PyPI &lt;https://pypi.org&gt; and other repositories &lt;https://packaging.python.org/glossary/#term-Package-Index&gt;. It provides build system independent uploads of source and binary distribution artifacts &lt;https://packaging.python.org/glossary/#term-Distribution-Package&gt; for both new and existing projects &lt;https://packaging.python.org/glossary/#term-Project&gt;.</p> <h2>WHY SHOULD I USE THIS?</h2>
<p>The goal of Twine is to improve PyPI interaction by improving security and testability.</p>
<p>The biggest reason to use Twine is that it securely authenticates you to PyPI over HTTPS using a verified connection, regardless of the underlying Python version. Meanwhile, <b>python setup.py upload</b> will only work correctly and securely if your build system, Python version, and underlying operating system are configured properly.</p>
<p>Secondly, Twine encourages you to build your distribution files. <b>python</b> <b>setup.py upload</b> only allows you to upload a package as a final step after building with <b>distutils</b> or <b>setuptools</b>, within the same command invocation. This means that you cannot test the exact file you're going to upload to PyPI to ensure that it works before uploading it.</p>
<p>Finally, Twine allows you to pre-sign your files and pass the <b>.asc</b> files into the command line invocation (<b>twine upload</b> <b>myproject-1.0.1.tar.gz myproject-1.0.1.tar.gz.asc</b>). This enables you to be assured that you're typing your <b>gpg</b> passphrase into <b>gpg</b> itself and not anything else, since <i>you</i> will be the one directly executing <b>gpg --detach-sign -a &lt;filename&gt;</b>.</p> <h2>FEATURES</h2> <ul> <li>Verified HTTPS connections</li> <li>Uploading doesn't require executing <b>setup.py</b></li> <li>Uploading files that have already been created, allowing testing of distributions before release</li> <li>Supports uploading any packaging format (including wheels &lt;https://packaging.python.org/glossary/#term-Wheel&gt;)</li>
</ul><h2>INSTALLATION</h2> 
<pre>pip install twine
</pre>
<h2>USING TWINE</h2> <dl> 
<dt>1.</dt> 
<dd>Create some distributions in the normal way:</dd>
</dl> 
<pre>python -m build
</pre>
<dl> 
<dt>2.</dt> 
<dd>Upload to Test PyPI &lt;https://packaging.python.org/guides/using-testpypi/&gt; and verify things look right:</dd>
</dl> 
<pre>twine upload -r testpypi dist/*
</pre>
<p>Twine will prompt for your username and password.</p>
<dl> 
<dt>3.</dt> 
<dd>Upload to PyPI &lt;https://pypi.org&gt;:</dd>
</dl> 
<pre>twine upload dist/*
</pre>
<dl> 
<dt>4.</dt> 
<dd>Done!</dd>
</dl><p><b>Note:</b></p> <p>Like many other command line tools, Twine does not show any characters when you enter your password.</p><p>If you're using Windows and trying to paste your username, password, or token in the Command Prompt or PowerShell, <b>Ctrl-V</b> and <b>Shift+Insert</b> won't work. Instead, you can use &quot;Edit &gt; Paste&quot; from the window menu, or enable &quot;Use Ctrl+Shift+C/V as Copy/Paste&quot; in &quot;Properties&quot;. This is a known issue &lt;https://bugs.python.org/issue37426&gt; with Python's <b>getpass</b> module.</p>
<p>More documentation on using Twine to upload packages to PyPI is in the Python Packaging User Guide &lt;https://packaging.python.org/tutorials/packaging-projects/&gt;.</p> <h2>COMMANDS</h2> <h3><b>twine</b> <b>upload</b></h3>
<p>Uploads one or more distributions to a repository.</p> 
<pre>usage: twine upload [-h] [-r REPOSITORY] [--repository-url REPOSITORY_URL]
                    [--attestations] [-s] [--sign-with SIGN_WITH]
                    [-i IDENTITY] [-u USERNAME] [-p PASSWORD]
                    [--non-interactive] [-c COMMENT]
                    [--config-file CONFIG_FILE] [--skip-existing]
                    [--cert path] [--client-cert path] [--verbose]
                    [--disable-progress-bar]
                    dist [dist ...]
positional arguments:
  dist                  The distribution files to upload to the repository
                        (package index). Usually dist/* . May additionally
                        contain a .asc file to include an existing signature
                        with the file upload.
options:
  -h, --help            show this help message and exit
  -r, --repository REPOSITORY
                        The repository (package index) to upload the package
                        to. Should be a section in the config file [default:
                        pypi]. (Can also be set via TWINE_REPOSITORY
                        environment variable.)
  --repository-url REPOSITORY_URL
                        The repository (package index) URL to upload the
                        package to. This overrides --repository. (Can also be
                        set via TWINE_REPOSITORY_URL environment variable.)
  --attestations        Upload each file's associated attestations.
  -s, --sign            Sign files to upload using GPG.
  --sign-with SIGN_WITH
                        GPG program used to sign uploads [default: gpg].
  -i, --identity IDENTITY
                        GPG identity used to sign files.
  -u, --username USERNAME
                        The username to authenticate to the repository
                        (package index) as. Has no effect on PyPI or TestPyPI.
                        (Can also be set via TWINE_USERNAME environment
                        variable.)
  -p, --password PASSWORD
                        The password to authenticate to the repository
                        (package index) with. (Can also be set via
                        TWINE_PASSWORD environment variable.)
  --non-interactive     Do not interactively prompt for username/password if
                        the required credentials are missing. (Can also be set
                        via TWINE_NON_INTERACTIVE environment variable.)
  -c, --comment COMMENT
                        The comment to include with the distribution file.
  --config-file CONFIG_FILE
                        The .pypirc config file to use.
  --skip-existing       Continue uploading files if one already exists. (Only
                        valid when uploading to PyPI. Other implementations
                        may not support this.)
  --cert path           Path to alternate CA bundle (can also be set via
                        TWINE_CERT environment variable).
  --client-cert path    Path to SSL client certificate, a single file
                        containing the private key and the certificate in PEM
                        format.
  --verbose             Show verbose output.
  --disable-progress-bar
                        Disable the progress bar.
</pre>
<h3><b>twine</b> <b>check</b></h3>
<p>Checks whether your distribution's long description will render correctly on PyPI.</p> 
<pre>usage: twine check [-h] [--strict] dist [dist ...]
positional arguments:
  dist        The distribution files to check, usually dist/*
options:
  -h, --help  show this help message and exit
  --strict    Fail on warnings
</pre>
<h3><b>twine</b> <b>register</b></h3>
<p>Pre-register a name with a repository before uploading a distribution.</p>
<p><b>Warning:</b></p> <p>Pre-registration is not supported on PyPI &lt;https://packaging.python.org/guides/migrating-to-pypi-org/#registering-package-names-metadata&gt;, so the <b>register</b> command is only necessary if you are using a different repository that requires it. See issue #1627 on Warehouse &lt;https://github.com/pypi/warehouse/issues/1627&gt; (the software running on PyPI) for more details.</p>
<pre>usage: twine register [-h] [-r REPOSITORY] [--repository-url REPOSITORY_URL]
                      [--attestations] [-s] [--sign-with SIGN_WITH]
                      [-i IDENTITY] [-u USERNAME] [-p PASSWORD]
                      [--non-interactive] [-c COMMENT]
                      [--config-file CONFIG_FILE] [--skip-existing]
                      [--cert path] [--client-cert path] [--verbose]
                      [--disable-progress-bar]
                      package
register operation is not required with PyPI.org
positional arguments:
  package               File from which we read the package metadata.
options:
  -h, --help            show this help message and exit
  -r, --repository REPOSITORY
                        The repository (package index) to upload the package
                        to. Should be a section in the config file [default:
                        pypi]. (Can also be set via TWINE_REPOSITORY
                        environment variable.)
  --repository-url REPOSITORY_URL
                        The repository (package index) URL to upload the
                        package to. This overrides --repository. (Can also be
                        set via TWINE_REPOSITORY_URL environment variable.)
  --attestations        Upload each file's associated attestations.
  -s, --sign            Sign files to upload using GPG.
  --sign-with SIGN_WITH
                        GPG program used to sign uploads [default: gpg].
  -i, --identity IDENTITY
                        GPG identity used to sign files.
  -u, --username USERNAME
                        The username to authenticate to the repository
                        (package index) as. Has no effect on PyPI or TestPyPI.
                        (Can also be set via TWINE_USERNAME environment
                        variable.)
  -p, --password PASSWORD
                        The password to authenticate to the repository
                        (package index) with. (Can also be set via
                        TWINE_PASSWORD environment variable.)
  --non-interactive     Do not interactively prompt for username/password if
                        the required credentials are missing. (Can also be set
                        via TWINE_NON_INTERACTIVE environment variable.)
  -c, --comment COMMENT
                        The comment to include with the distribution file.
  --config-file CONFIG_FILE
                        The .pypirc config file to use.
  --skip-existing       Continue uploading files if one already exists. (Only
                        valid when uploading to PyPI. Other implementations
                        may not support this.)
  --cert path           Path to alternate CA bundle (can also be set via
                        TWINE_CERT environment variable).
  --client-cert path    Path to SSL client certificate, a single file
                        containing the private key and the certificate in PEM
                        format.
  --verbose             Show verbose output.
  --disable-progress-bar
                        Disable the progress bar.
</pre>
<h2>CONFIGURATION</h2>
<p>Twine can read repository configuration from a <b>.pypirc</b> file, either in your home directory, or provided with the <b>--config-file</b> option. For details on writing and using <b>.pypirc</b>, see the specification &lt;https://packaging.python.org/specifications/pypirc/&gt; in the Python Packaging User Guide.</p> <h3>Environment Variables</h3>
<p>Twine also supports configuration via environment variables. Options passed on the command line will take precedence over options set via environment variables. Definition via environment variable is helpful in environments where it is not convenient to create a <b>.pypirc</b> file (for example, on a CI/build server).</p> <ul> <li><b>TWINE_USERNAME</b> - the username to use for authentication to the repository.</li> <li><b>TWINE_PASSWORD</b> - the password to use for authentication to the repository.</li> <li><b>TWINE_REPOSITORY</b> - the repository configuration, either defined as a section in <b>.pypirc</b> or provided as a full URL.</li> <li><b>TWINE_REPOSITORY_URL</b> - the repository URL to use.</li> <li><b>TWINE_CERT</b> - custom CA certificate to use for repositories with self-signed or untrusted certificates.</li> <li><b>TWINE_NON_INTERACTIVE</b> - Do not interactively prompt for username/password if the required credentials are missing.</li>
</ul><h3>Proxy Support</h3>
<p>Twine can be configured to use a proxy by setting environment variables. For example, to use a proxy for just the <b>twine</b> command, without <b>export</b>-ing it for other tools:</p> 
<pre>HTTPS_PROXY=socks5://user:pass@host:port twine upload dist/*
</pre>
<p>For more information, see the Requests documentation on Proxies &lt;https://requests.readthedocs.io/en/latest/user/advanced.html#proxies&gt; and SOCKS &lt;https://requests.readthedocs.io/en/latest/user/advanced.html#socks&gt;, and an in-depth article about proxy environment variables &lt;https://about.gitlab.com/blog/2021/01/27/we-need-to-talk-no-proxy/&gt;.</p> <h2>KEYRING SUPPORT</h2>
<p>Instead of typing in your password every time you upload a distribution, Twine allows storing a username and password securely using keyring &lt;https://pypi.org/project/keyring/&gt;. Keyring is installed with Twine but for some systems (Linux mainly) may require additional installation steps &lt;https://pypi.org/project/keyring/#installation-linux&gt;.</p>
<p>Once Twine is installed, use the <b>keyring</b> program to set a username and password to use for each repository to which you may upload.</p>
<p>For example, to set an API token for PyPI:</p> 
<pre>keyring set https://upload.pypi.org/legacy/ __token__
</pre>
<p>and paste your API key when prompted.</p>
<p>For a different repository, replace the URL with the relevant repository URL. For example, for Test PyPI, use <b>https://test.pypi.org/legacy/</b>.</p>
<p><b>Note:</b></p> <p>If you are using Linux in a headless environment (such as on a server) you'll need to do some additional steps to ensure that Keyring can store secrets securely. See Using Keyring on headless systems &lt;https://keyring.readthedocs.io/en/latest/#using-keyring-on-headless-linux-systems&gt;.</p><h3>Disabling Keyring</h3>
<p>In most cases, simply not setting a password with <b>keyring</b> will allow Twine to fall back to prompting for a password. In some cases, the presence of Keyring will cause unexpected or undesirable prompts from the backing system. In these cases, it may be desirable to disable Keyring altogether. To disable Keyring, run:</p> 
<pre>keyring --disable
</pre>
<p>See Twine issue #338 &lt;https://github.com/pypa/twine/issues/338&gt; for discussion and background.</p> <h2>Author</h2>
<p>Donald Stufft, Individual contributors</p> <h2>Copyright</h2>
<p>2019, Donald Stufft and individual contributors</p>
