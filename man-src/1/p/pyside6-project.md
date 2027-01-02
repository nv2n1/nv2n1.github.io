---
title: "pyside6-project(1)"
name: "pyside6-project"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-project/"
description: "pyside6-project – project"
---

<p>pyside6-project – project</p> <h2>DESCRIPTION</h2>
<p>usage: project.py [-h] [--quiet] [--dry-run] [--force] [--qml-module]</p>
<dl> 
 
<dd>{new-quick,new-ui,new-widget,build,run,clean,qmllint,deploy,lupdate,migrate-pyproject} ...</dd>
</dl>
<p>pyside6-project is a command line tool for creating, building and deploying Qt for Python applications. It operates on project files which are also used by Qt Creator.</p>
<p>Official documentation: https://doc.qt.io/qtforpython-6/tools/pyside-project.html</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>{new-quick,new-ui,new-widget,build,run,clean,qmllint,deploy,lupdate,migrate-pyproject}</dd>
</dl>
<dl> 
<dt>new-quick</dt> 
<dd>Create a new Qt Quick project</dd> 
<dt>new-ui</dt> 
<dd>Create a new Qt Widgets Form project</dd> 
<dt>new-widget</dt> 
<dd>Create a new Qt Widgets project</dd> 
<dt>build</dt> 
<dd>Build the project. Compiles resources, UI files, and QML files if existing and necessary.</dd> 
<dt>run</dt> 
<dd>Build and run the project.</dd> 
<dt>clean</dt> 
<dd>Clean build artifacts and generated files from the project directory.</dd> 
<dt>qmllint</dt> 
<dd>Run the qmllint tool on QML files in the project.</dd> 
<dt>deploy</dt> 
<dd>Create a deployable package of the application including all dependencies.</dd> 
<dt>lupdate</dt> 
<dd>Update translation files (.ts) with new strings from source files.</dd> 
<dt>migrate-pyproject</dt> 
<dd>Migrate a *.pyproject file to pyproject.toml format.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Quiet</dd> 
<dt><b>--dry-run</b>, <b>-n</b></dt> 
<dd>Only print commands</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Force rebuild</dd> 
<dt><b>--qml-module</b>, <b>-Q</b></dt> 
<dd>Perform check for QML module</dd>
</dl>
