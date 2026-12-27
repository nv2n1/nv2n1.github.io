---
title: "mariadb-service-convert(1)"
name: "mariadb-service-convert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-service-convert/"
description: "mariadb-service-convert – generate a mariadb.service file based on the current mariadb settings"
---

<p>mariadb-service-convert – generate a mariadb.service file based on the current mariadb settings</p> <h2>DESCRIPTION</h2>
<p>Use: Generate a mariadb.service file based on the current mariadb settings. This is to assist distro maintainers in migrating to systemd service definations from a user mariadbd-safe settings in the my.cnf files.</p>
<p>Redirect output to user directory like /etc/systemd/system/mariadb.service.d/migrated-from-my.cnf-settings.conf</p>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p>
