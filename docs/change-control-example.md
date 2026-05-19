# Change Control Example

## Change Summary

Apply a Linux baseline and deploy a sample service unit using Ansible playbooks.

## Scope

- Install baseline packages
- Create managed directories
- Disable SSH password authentication
- Write application environment file
- Render a systemd unit
- Validate service readiness through a health check playbook

## Rollback

- Restore `/etc/ssh/sshd_config` from Ansible backup
- Remove `/etc/systemd/system/sample-api.service`
- Run `systemctl daemon-reload`
- Remove `/opt/sample-api` and `/opt/company` if required

## Validation

```bash
make validate
make render-plan
```
