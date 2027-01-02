---
title: "nox(1)"
name: "nox"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nox/"
description: "nox – Flexible test automation"
---

<p>nox – Flexible test automation</p> <h2>DESCRIPTION</h2>
<p>usage: nox [-h] [--version] [--script-mode {none,fresh,reuse}]</p>
<dl> 
 
<dd>[--script-venv-backend SCRIPT_VENV_BACKEND] [-l] [--json] [-s [SESSIONS ...]] [-p [PYTHONS ...]] [-k KEYWORDS] [-t [TAGS ...]] [-v] [--no-verbose] [-ts] [-db {conda,mamba,micromamba,virtualenv,venv,uv,none}] [-fb {conda,mamba,micromamba,virtualenv,venv,uv,none}] [--no-venv] [--reuse-venv {yes,no,always,never}] [-r] [-N] [-R] [-f NOXFILE] [--envdir ENVDIR] [--download-python {auto,never,always}] [--extra-pythons [EXTRA_PYTHONS ...]] [-P [FORCE_PYTHONS ...]] [-x] [--no-stop-on-first-error] [--error-on-missing-interpreters] [--no-error-on-missing-interpreters] [--error-on-external-run] [--no-error-on-external-run] [--install-only] [--no-install] [--report REPORT] [--non-interactive] [--nocolor] [--forcecolor] ...</dd>
</dl>
<p>Nox is a Python automation toolkit.</p> <h3>General options:</h3>
<dl> 
 
<dd>These are general arguments used when invoking Nox.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the Nox version and exit.</dd>
</dl>
<p><b>--script-mode</b> {none,fresh,reuse}</p>
<p><b>--script-venv-backend</b> SCRIPT_VENV_BACKEND</p>
<dl> 
<dt>posargs</dt> 
<dd>Arguments following ``--`` that are passed through to the session(s).</dd> 
<dt><b>-f</b>, <b>--noxfile</b> NOXFILE</dt> 
<dd>Location of the Python file containing Nox sessions.</dd>
</dl> <h3>Sessions options:</h3>
<dl> 
 
<dd>These arguments are used to control which Nox session(s) to execute.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--list-sessions</b>, <b>--list</b></dt> 
<dd>List all available sessions and exit.</dd> 
<dt><b>--json</b></dt> 
<dd>JSON output formatting. Requires list-sessions currently.</dd> 
<dt><b>-s</b>, <b>-e</b>, <b>--sessions</b>, <b>--session</b> [SESSIONS ...]</dt> 
<dd>Which sessions to run. By default, all sessions will run.</dd> 
<dt><b>-k</b>, <b>--keywords</b> KEYWORDS</dt> 
<dd>Only run sessions that match the given expression.</dd> 
<dt><b>-t</b>, <b>--tags</b> [TAGS ...]</dt> 
<dd>Only run sessions with the given tags.</dd>
</dl> <h3>Python options:</h3>
<dl> 
 
<dd>These arguments are used to control which Python version(s) to use.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--pythons</b>, <b>--python</b> [PYTHONS ...]</dt> 
<dd>Only run sessions that use the given python interpreter versions.</dd> 
<dt><b>--download-python</b>, <b>--download-python</b> {auto,never,always}</dt> 
<dd>When should nox download python standalone builds to run the sessions, defaults to 'auto' which will download when the version requested can't be found in the running environment.</dd> 
<dt><b>--extra-pythons</b>, <b>--extra-python</b> [EXTRA_PYTHONS ...]</dt> 
<dd>Additionally, run sessions using the given python interpreter versions.</dd> 
<dt><b>-P</b>, <b>--force-pythons</b>, <b>--force-python</b> [FORCE_PYTHONS ...]</dt> 
<dd>Run sessions with the given interpreters instead of those listed in the Noxfile. This is a shorthand for ``--python=X.Y <b>--extra-python</b>=<i>X</i>.Y``. It will also work on sessions that don't have any interpreter parametrized.</dd>
</dl> <h3>Environment options:</h3>
<dl> 
 
<dd>These arguments are used to control Nox's creation and usage of virtual environments.</dd>
</dl>
<dl> 
<dt><b>-db</b>, <b>--default-venv-backend</b> {conda,mamba,micromamba,virtualenv,venv,uv,none}</dt> 
<dd>Virtual environment backend to use by default for Nox sessions, this is ``'virtualenv'`` by default but any of ``['conda', 'mamba', 'micromamba', 'virtualenv', 'venv', 'uv', 'none']`` are accepted.</dd> 
<dt><b>-fb</b>, <b>--force-venv-backend</b> {conda,mamba,micromamba,virtualenv,venv,uv,none}</dt> 
<dd>Virtual environment backend to force-use for all Nox sessions in this run, overriding any other venv backend declared in the Noxfile and ignoring the default backend. Any of ``['conda', 'mamba', 'micromamba', 'virtualenv', 'venv', 'uv', 'none']`` are accepted.</dd> 
<dt><b>--no-venv</b></dt> 
<dd>Runs the selected sessions directly on the current interpreter, without creating a venv. This is an alias for '--force-venv-backend none'.</dd> 
<dt><b>--reuse-venv</b> {yes,no,always,never}</dt> 
<dd>Controls existing virtualenvs recreation. This is ``'no'`` by default, but any of ``('yes', 'no', 'always', 'never')`` are accepted.</dd> 
<dt><b>-r</b>, <b>--reuse-existing-virtualenvs</b></dt> 
<dd>This is an alias for '--reuse-venv=yes|no'.</dd> 
<dt><b>-N</b>, <b>--no-reuse-existing-virtualenvs</b></dt> 
<dd>Disables <b>--reuse-existing-virtualenvs</b> if it is enabled in the Noxfile.</dd> 
<dt><b>-R</b></dt> 
<dd>Reuse existing virtualenvs and skip package reinstallation. This is an alias for '--reuse-existingvirtualenvs <b>--no-install</b>'.</dd> 
<dt><b>--envdir</b> ENVDIR</dt> 
<dd>Directory where Nox will store virtualenvs, this is ``.nox`` by default.</dd>
</dl> <h3>Execution options:</h3>
<dl> 
 
<dd>These arguments are used to control execution of sessions.</dd>
</dl>
<dl> 
<dt><b>-x</b>, <b>--stop-on-first-error</b></dt> 
<dd>Stop after the first error.</dd> 
<dt><b>--no-stop-on-first-error</b></dt> 
<dd>Disables <b>--stop-on-first-error</b> if it is enabled in the Noxfile.</dd> 
<dt><b>--error-on-missing-interpreters</b></dt> 
<dd>Error instead of skipping sessions if an interpreter can not be located.</dd> 
<dt><b>--no-error-on-missing-interpreters</b></dt> 
<dd>Disables <b>--error-on-missing-interpreters</b> if it is enabled in the Noxfile.</dd> 
<dt><b>--error-on-external-run</b></dt> 
<dd>Error if run() is used to execute a program that isn't installed in a session's virtualenv.</dd> 
<dt><b>--no-error-on-external-run</b></dt> 
<dd>Disables <b>--error-on-external-run</b> if it is enabled in the Noxfile.</dd> 
<dt><b>--install-only</b></dt> 
<dd>Skip session.run invocations in the Noxfile.</dd> 
<dt><b>--no-install</b></dt> 
<dd>Skip invocations of session methods for installing packages (session.install, session.conda_install, session.run_install) when a virtualenv is being reused.</dd> 
<dt><b>--non-interactive</b></dt> 
<dd>Force session.interactive to always be False, even in interactive sessions.</dd>
</dl> <h3>Reporting options:</h3>
<dl> 
 
<dd>These arguments are used to control Nox's reporting during execution.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Logs the output of all commands run including commands marked silent.</dd> 
<dt><b>--no-verbose</b></dt> 
<dd>Disables <b>--verbose</b> if it is enabled in the Noxfile.</dd> 
<dt><b>-ts</b>, <b>--add-timestamp</b></dt> 
<dd>Adds a timestamp to logged output.</dd> 
<dt><b>--report</b> REPORT</dt> 
<dd>Output a report of all sessions to the given filename.</dd> 
<dt><b>--nocolor</b>, <b>--no-color</b></dt> 
<dd>Disable all color output.</dd> 
<dt><b>--forcecolor</b>, <b>--force-color</b></dt> 
<dd>Force color output, even if stdout is not an interactive terminal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>nox</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>nox</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info nox</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
